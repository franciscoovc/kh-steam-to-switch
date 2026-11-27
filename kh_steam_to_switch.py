#!/usr/bin/env python3
"""
KH Steam -> Switch save transfer
================================

Copies Kingdom Hearts HD 1.5+2.5 ReMIX save files from the Steam (PC) version
into a JKSV backup (.zip or folder) of the native Nintendo Switch version.

The Steam files are named like  KHIIFM_WW.png  and the Switch ones  KHIIFM.png;
the content format is the same, only the "_WW" suffix changes.

Usage:
  GUI:  python kh_steam_to_switch.py
  CLI:  python kh_steam_to_switch.py --steam "<steam save folder>" \
            --backup "<JKSV backup .zip or folder>" --games KHIIFM

The original backup is never modified: a new "<name>_steam.zip" (or folder)
is created next to it.
"""

from __future__ import annotations

import argparse
import tempfile
import os
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

APP_NAME = "KH Steam -> Switch"
VERSION = "1.0.0"

# Switch filename -> (description, tested?)
GAMES = {
    "KHIIFM": ("Kingdom Hearts II Final Mix", True),
    "KHFM": ("Kingdom Hearts Final Mix", True),
    "KHReCoM": ("Kingdom Hearts Re:Chain of Memories", False),
    "KHFM_Theater": ("Kingdom Hearts Final Mix (Theater)", False),
}

# Files that belong to the Switch collection itself and must NOT be replaced.
PROTECTED = {"KH1.5+2.5_system.png", "config1525.dat", ".nx_save_meta.bin"}
# Files used to locate the game folder inside a JKSV backup.
MARKERS = ("KH1.5+2.5_system.png", "config1525.dat")


class TransferError(Exception):
    pass


def clean_stem(stem: str) -> str:
    """'pruebakh1[1]' -> 'pruebakh1' (Windows adds [1] to temp copies)."""
    return re.sub(r"\[\d+\]$", "", stem)


def is_temp_copy(path: Path) -> bool:
    """True when Windows handed us a temporary copy (e.g. a file picked from
    the Switch over MTP/DBI, or opened straight from a download)."""
    p = str(path).lower()
    temp = tempfile.gettempdir().lower()
    return ("inetcache" in p or "\\appdata\\local\\temp" in p
            or p.startswith(temp))


def desktop_dir() -> Path:
    home = Path(os.environ.get("USERPROFILE", Path.home()))
    for d in (home / "Desktop", home / "Escritorio",
              Path(os.environ.get("OneDrive", home)) / "Desktop",
              Path(os.environ.get("OneDrive", home)) / "Escritorio"):
        if d.is_dir():
            return d
    return home


def default_output(backup: Path) -> Path:
    folder = desktop_dir() if is_temp_copy(backup) else backup.parent
    if backup.is_dir():
        return folder / (backup.name + "_steam")
    return folder / (clean_stem(backup.stem) + "_steam.zip")


def reveal(path: Path) -> None:
    """Open the file manager with the output selected (Windows only)."""
    if sys.platform.startswith("win"):
        subprocess.Popen(["explorer", "/select,", str(path)])


# --------------------------------------------------------------------------- #
# Steam side
# --------------------------------------------------------------------------- #
def default_steam_root() -> Path:
    home = Path(os.environ.get("USERPROFILE", Path.home()))
    return home / "Documents" / "My Games" / "KINGDOM HEARTS HD 1.5+2.5 ReMIX" / "Steam"


def find_steam_folders() -> list[Path]:
    """Return every Steam user folder (…/Steam/<SteamID>) that has saves."""
    candidates = []
    roots = [default_steam_root()]
    # OneDrive often redirects Documents
    onedrive = os.environ.get("OneDrive")
    if onedrive:
        roots.append(Path(onedrive) / "Documents" / "My Games"
                     / "KINGDOM HEARTS HD 1.5+2.5 ReMIX" / "Steam")
        roots.append(Path(onedrive) / "Documentos" / "My Games"
                     / "KINGDOM HEARTS HD 1.5+2.5 ReMIX" / "Steam")
    for root in roots:
        if root.is_dir():
            for sub in sorted(root.iterdir()):
                if sub.is_dir() and any(sub.glob("*_WW.png")):
                    candidates.append(sub)
    return candidates


def steam_file_for(steam_dir: Path, game: str) -> Path:
    return steam_dir / f"{game}_WW.png"


# --------------------------------------------------------------------------- #
# JKSV side
# --------------------------------------------------------------------------- #
def _find_prefix(names: list[str]) -> str:
    """Return the path prefix (inside the backup) of the game save folder."""
    for name in names:
        norm = name.replace("\\", "/")
        base = norm.rsplit("/", 1)[-1]
        if base in MARKERS:
            return norm[: len(norm) - len(base)]
    raise TransferError(
        "Este respaldo no parece ser de Kingdom Hearts HD 1.5+2.5 ReMIX "
        "(no se encontró KH1.5+2.5_system.png ni config1525.dat).\n"
        "Abre el juego en la Switch, guarda una vez y vuelve a hacer el respaldo con JKSV."
    )


def transfer_zip(steam_dir: Path, backup_zip: Path, games: list[str],
                 out_path: Path | None = None) -> tuple[Path, list[str]]:
    if out_path is None:
        out_path = default_output(backup_zip)
    if out_path.resolve() == backup_zip.resolve():
        raise TransferError("El archivo de salida no puede ser el mismo que el respaldo original.")

    replacements: dict[str, bytes] = {}
    for g in games:
        src = steam_file_for(steam_dir, g)
        if not src.is_file():
            raise TransferError(f"No se encontró {src.name} en la carpeta de Steam:\n{steam_dir}")
        replacements[g + ".png"] = src.read_bytes()

    with zipfile.ZipFile(backup_zip, "r") as zin:
        infos = zin.infolist()
        prefix = _find_prefix([i.filename for i in infos])
        done: list[str] = []
        out_path.parent.mkdir(parents=True, exist_ok=True)
        tmp = out_path.with_suffix(".tmp")
        with zipfile.ZipFile(tmp, "w") as zout:
            for info in infos:
                base = info.filename.replace("\\", "/").rsplit("/", 1)[-1]
                in_game_dir = info.filename.replace("\\", "/").startswith(prefix)
                if in_game_dir and base in replacements and base not in PROTECTED:
                    new_info = zipfile.ZipInfo(info.filename, date_time=info.date_time)
                    new_info.compress_type = info.compress_type
                    new_info.external_attr = info.external_attr
                    zout.writestr(new_info, replacements.pop(base))
                    done.append(base)
                else:
                    zout.writestr(info, zin.read(info.filename))
            # Games that did not exist yet in the Switch backup: add them.
            for base, data in replacements.items():
                zout.writestr(prefix + base, data, compress_type=zipfile.ZIP_DEFLATED)
                done.append(base + " (nuevo)")
    os.replace(tmp, out_path)
    return out_path, done


def transfer_folder(steam_dir: Path, backup_dir: Path, games: list[str],
                    out_path: Path | None = None) -> tuple[Path, list[str]]:
    if out_path is None:
        out_path = default_output(backup_dir)
    if out_path.exists():
        raise TransferError(f"Ya existe la carpeta de salida:\n{out_path}\nBórrala o renómbrala primero.")

    names = [str(p.relative_to(backup_dir)).replace("\\", "/")
             for p in backup_dir.rglob("*") if p.is_file()]
    prefix = _find_prefix(names)
    for g in games:
        if not steam_file_for(steam_dir, g).is_file():
            raise TransferError(f"No se encontró {g}_WW.png en la carpeta de Steam:\n{steam_dir}")

    shutil.copytree(backup_dir, out_path)
    done = []
    for g in games:
        dst = out_path / prefix / f"{g}.png"
        existed = dst.exists()
        shutil.copy2(steam_file_for(steam_dir, g), dst)
        done.append(f"{g}.png" + ("" if existed else " (nuevo)"))
    return out_path, done


def transfer(steam_dir: Path, backup: Path, games: list[str],
             out_path: Path | None = None) -> tuple[Path, list[str]]:
    if not games:
        raise TransferError("Selecciona al menos un juego.")
    if not steam_dir.is_dir():
        raise TransferError(f"La carpeta de Steam no existe:\n{steam_dir}")
    if backup.is_file() and zipfile.is_zipfile(backup):
        return transfer_zip(steam_dir, backup, games, out_path)
    if backup.is_dir():
        return transfer_folder(steam_dir, backup, games, out_path)
    if backup.suffix.lower() == ".rar":
        raise TransferError("JKSV no usa .rar. Selecciona el .zip original que creó JKSV.")
    raise TransferError(f"El respaldo debe ser un .zip o una carpeta de JKSV:\n{backup}")


# --------------------------------------------------------------------------- #
# GUI
# --------------------------------------------------------------------------- #
def run_gui() -> None:
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk

    root = tk.Tk()
    root.title(f"{APP_NAME} v{VERSION}")
    root.resizable(False, False)
    pad = {"padx": 8, "pady": 4}

    steam_var = tk.StringVar()
    backup_var = tk.StringVar()
    found = find_steam_folders()
    if found:
        steam_var.set(str(found[0]))

    frm = ttk.Frame(root, padding=12)
    frm.grid()

    ttk.Label(frm, text="1. Carpeta de partidas de Steam").grid(row=0, column=0, sticky="w", **pad)
    ttk.Entry(frm, textvariable=steam_var, width=60).grid(row=1, column=0, **pad)
    ttk.Button(frm, text="Buscar...", command=lambda: steam_var.set(
        filedialog.askdirectory(initialdir=steam_var.get() or str(default_steam_root())) or steam_var.get()
    )).grid(row=1, column=1, **pad)

    ttk.Label(frm, text="2. Respaldo de JKSV (.zip) de la Switch").grid(row=2, column=0, sticky="w", **pad)
    ttk.Entry(frm, textvariable=backup_var, width=60).grid(row=3, column=0, **pad)

    def pick_backup():
        p = filedialog.askopenfilename(filetypes=[("Respaldo JKSV", "*.zip"), ("Todos", "*.*")])
        if p:
            backup_var.set(p)

    ttk.Button(frm, text="Buscar...", command=pick_backup).grid(row=3, column=1, **pad)

    ttk.Label(frm, text="3. Juegos a pasar").grid(row=4, column=0, sticky="w", **pad)
    game_vars: dict[str, tk.BooleanVar] = {}
    box = ttk.Frame(frm)
    box.grid(row=5, column=0, columnspan=2, sticky="w", padx=16)
    for i, (code, (desc, tested)) in enumerate(GAMES.items()):
        v = tk.BooleanVar(value=(code == "KHIIFM"))
        game_vars[code] = v
        label = desc + ("" if tested else "  (experimental)")
        ttk.Checkbutton(box, text=label, variable=v).grid(row=i, column=0, sticky="w")

    def go():
        games = [g for g, v in game_vars.items() if v.get()]
        backup = Path(backup_var.get().strip())
        out_path = None
        if backup.is_file():
            suggested = default_output(backup)
            chosen = filedialog.asksaveasfilename(
                title="Guardar el respaldo convertido",
                initialdir=str(suggested.parent),
                initialfile=suggested.name,
                defaultextension=".zip",
                filetypes=[("Respaldo JKSV", "*.zip")],
            )
            if not chosen:
                return
            out_path = Path(chosen)
        try:
            out, done = transfer(Path(steam_var.get().strip()), backup, games, out_path)
        except TransferError as e:
            messagebox.showerror(APP_NAME, str(e))
            return
        except Exception as e:  # noqa: BLE001
            messagebox.showerror(APP_NAME, f"Error inesperado:\n{e}")
            return
        messagebox.showinfo(
            APP_NAME,
            "¡Listo!\n\nArchivos pasados: " + ", ".join(done) +
            f"\n\nSe creó:\n{out}\n\n"
            "Ahora arrastra ese archivo a la SD, en la misma carpeta de JKSV donde está el "
            "respaldo original (si usas DBI: 1: SD Card > JKSV > KINGDOM HEARTS...), "
            "y en la Switch elige Restore sobre él.\n\nSe abrirá la carpeta con el archivo seleccionado."
        )
        reveal(out)

    ttk.Button(frm, text="Convertir", command=go).grid(row=6, column=0, columnspan=2, pady=12)
    ttk.Label(frm, text="Haz siempre un respaldo antes. El respaldo original no se modifica.",
              foreground="gray").grid(row=7, column=0, columnspan=2)
    root.mainloop()


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--steam", help="Carpeta de Steam (…/Steam/<SteamID>). Si se omite, se detecta.")
    ap.add_argument("--backup", help="Respaldo JKSV (.zip o carpeta)")
    ap.add_argument("--games", nargs="+", default=["KHIIFM"], choices=list(GAMES),
                    help="Juegos a pasar (por defecto: KHIIFM)")
    ap.add_argument("--version", action="version", version=VERSION)
    args = ap.parse_args(argv)

    if not args.backup:
        run_gui()
        return 0

    steam = Path(args.steam) if args.steam else None
    if steam is None:
        found = find_steam_folders()
        if not found:
            print("No se encontró la carpeta de Steam; usa --steam.", file=sys.stderr)
            return 2
        steam = found[0]
    try:
        out, done = transfer(steam, Path(args.backup), args.games)
    except TransferError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    print("Pasados:", ", ".join(done))
    print("Creado:", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
