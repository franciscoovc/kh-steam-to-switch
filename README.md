# KH Steam → Switch

Pasa tus partidas de **Kingdom Hearts HD 1.5+2.5 ReMIX** de **Steam (PC)** a la versión **nativa de Nintendo Switch** en unos cuantos clics.

> 🇺🇸 *English summary at the bottom.*

---

## 📖 ¿Qué hace esto y por qué funciona?

En la versión de PC, Kingdom Hearts guarda tus partidas como archivos `.png`. La versión **nativa** de Switch usa **exactamente el mismo formato**; lo único que cambia es el nombre:

| Steam (PC) | Nintendo Switch | Juego | Estado |
|---|---|---|---|
| `KHFM_WW.png` | `KHFM.png` | Kingdom Hearts Final Mix | ✅ Probado |
| `KHIIFM_WW.png` | `KHIIFM.png` | Kingdom Hearts II Final Mix | ✅ Probado |
| `KHReCoM_WW.png` | `KHReCoM.png` | Re:Chain of Memories | ⚠️ Experimental |
| `KHFM_Theater_WW.png` | `KHFM_Theater.png` | KH Final Mix (Theater) | ⚠️ Experimental |

El problema es que la Switch no te deja copiar partidas a mano. Por eso se usa **JKSV**, un programa que respalda y restaura partidas en una Switch con CFW. Esta herramienta toma un respaldo de JKSV, le mete tu partida de Steam con el nombre correcto y te devuelve un respaldo nuevo listo para restaurar.

---

## ✅ Lo que necesitas

Antes de empezar, revisa que tengas **todo** esto:

### En la Switch
1. **Una Switch con CFW (liberada)** con **Atmosphère**, que normalmente se inicia con **Hekate**.
   - Si tu Switch no está liberada, esta herramienta **no** te sirve. Este tutorial no explica cómo liberarla; para eso existen guías de la comunidad como la [NH Switch Guide](https://switch.hacks.guide/).
2. **JKSV instalado.** Es **obligatorio**; sin él no se pueden sacar ni meter partidas. Mira [cómo instalarlo](#-paso-0-instalar-jksv-solo-la-primera-vez).
3. **Kingdom Hearts HD 1.5+2.5 ReMIX en su versión NATIVA**, la que salió en octubre de 2026.
   - ❌ **No** funciona con la *Cloud Version* (la de streaming), porque sus partidas están en servidores de Square Enix y no en tu consola.
   - Si en el menú de la Switch el juego dice "Cloud Version", es la versión equivocada.

### En la PC
4. **Kingdom Hearts HD 1.5+2.5 ReMIX de Steam** con partidas guardadas.
5. **Una forma de pasar archivos entre la PC y la SD de la Switch**, cualquiera de estas:
   - Sacar la microSD y conectarla a la PC con un lector, o
   - **DBI** en modo MTP: conectas la Switch por cable USB y aparece en "Este equipo" como si fuera un celular.

---

## 🧰 Paso 0: instalar JKSV (solo la primera vez)

Si ya tienes JKSV, sáltate este paso.

1. Descarga `JKSV.nro` desde la sección **Releases** de [JKSV en GitHub](https://github.com/J-D-K/JKSV/releases).
2. Copia `JKSV.nro` a la microSD, dentro de la carpeta **`switch`** (`sd:/switch/JKSV.nro`).
3. Enciende la Switch con CFW (Atmosphère).
4. Abre el **Menú Homebrew**: **mantén presionado R** y, sin soltarlo, abre el **Álbum** desde el menú principal.
5. En la lista aparece **JKSV**. Ábrelo y listo.

> 💡 Es mejor abrir el Menú Homebrew manteniendo **R** sobre un **juego** en lugar del Álbum, porque así los programas tienen más memoria. Para JKSV, el Álbum funciona bien.

---

## 🎮 Paso 1: crear un respaldo en la Switch

Necesitamos un respaldo "base" para que JKSV reconozca el juego.

1. Abre **Kingdom Hearts HD 1.5+2.5 ReMIX** en la Switch.
2. Entra al juego que quieres pasar (por ejemplo, KH2), empieza una partida y **guarda una vez**. No importa en qué slot; esto solo crea el archivo de guardado en la consola.
3. Cierra el juego.
4. Abre **JKSV** (Menú Homebrew → JKSV).
5. Selecciona tu **usuario** y luego **KINGDOM HEARTS -HD 1.5+2.5 ReMIX-**.
6. Elige **New Backup**, ponle un nombre (por ejemplo `prueba`) y confirma.
7. JKSV crea un archivo **.zip** en la SD:
   ```
   sd:/JKSV/KINGDOM HEARTS - HD 1.5+2.5 ReMIX -/prueba.zip
   ```

> ⚠️ Guarda una copia de ese .zip en tu PC. Es tu "botón de deshacer" si algo sale mal.

---

## 💻 Paso 2: convertir en la PC

1. Descarga **`KH-Steam-to-Switch.exe`** desde [Releases](../../releases) y ábrelo.
   - Si Windows muestra *"Windows protegió su PC"*, da clic en **Más información → Ejecutar de todas formas**. El aviso sale porque el programa no tiene firma digital, no porque sea peligroso. El código está en este repositorio para que lo revises.
2. **Carpeta de Steam:** normalmente se detecta sola. Si no, búscala en:
   ```
   Documentos\My Games\KINGDOM HEARTS HD 1.5+2.5 ReMIX\Steam\<un número largo>
   ```
   Ahí deben estar archivos como `KHIIFM_WW.png`.
3. **Respaldo de JKSV:** da clic en **Buscar...** y elige el `.zip` del paso 1. Puedes elegirlo:
   - desde la microSD en el lector, o
   - directamente desde la Switch conectada con DBI: `Switch > 1: SD Card > JKSV > KINGDOM HEARTS...`
4. Marca **solo** los juegos que quieres pasar.
5. Da clic en **Convertir** y elige dónde guardar el archivo nuevo. Si tomaste el respaldo desde DBI, se sugiere el Escritorio.
6. Se crea un archivo **`prueba_steam.zip`** y se abre la carpeta donde quedó. Tu respaldo original no se modifica.

---

## 🔁 Paso 3: restaurar en la Switch

1. Copia **`prueba_steam.zip`** a la **misma carpeta** de JKSV donde estaba el original:
   ```
   sd:/JKSV/KINGDOM HEARTS - HD 1.5+2.5 ReMIX -/
   ```
   Con DBI: arrástralo a `Switch > 1: SD Card > JKSV > KINGDOM HEARTS...`
2. En la Switch abre **JKSV**, entra a tu usuario y luego a **KINGDOM HEARTS**.
3. Selecciona **`prueba_steam`** y elige **Restore**. Confirma manteniendo presionado **A**.
4. Abre el juego y **carga tu partida**. 🎉

### ¿Salió mal?
Restaura en JKSV tu respaldo original (`prueba.zip`) y la Switch vuelve a quedar como estaba.

---

## ❓ Problemas comunes

| Problema | Solución |
|---|---|
| JKSV no aparece en el Menú Homebrew | Revisa que el archivo esté en `sd:/switch/JKSV.nro`, con la carpeta `switch` en minúsculas. |
| No aparece Kingdom Hearts en JKSV | Primero tienes que abrir el juego y **guardar al menos una vez**. |
| El programa dice que el respaldo "no parece ser de Kingdom Hearts" | Elegiste un respaldo de otro juego, o la versión Cloud. Haz el paso 1 con la versión nativa. |
| "JKSV no usa .rar" | Elige el `.zip` que creó JKSV; no lo vuelvas a comprimir con WinRAR. |
| JKSV no ve el respaldo nuevo | Tiene que estar en la **misma carpeta** que el original y ser `.zip`. |
| El archivo se guardó en una carpeta rara (`AppData\...\INetCache`) | Al convertir, elige el Escritorio en la ventana de "Guardar como". Esa carpeta es una copia temporal que Windows crea cuando eliges el respaldo desde DBI. |
| La partida sale como dañada | Restaura tu respaldo original y [abre un issue](../../issues) diciendo qué juego intentaste pasar. |

---

## 🧑‍💻 Usarlo desde el código (opcional)

Necesitas Python 3.9 o superior. No tiene dependencias externas.

```bash
python kh_steam_to_switch.py              # abre la ventana
python kh_steam_to_switch.py --backup "prueba.zip" --games KHIIFM
python kh_steam_to_switch.py --steam "ruta\Steam\7656..." --backup "prueba.zip" --games KHIIFM KHFM
```

---

## ⚖️ Aviso

Proyecto no oficial y sin relación con Square Enix, Disney, Nintendo ni Valve. Úsalo bajo tu propio riesgo y **siempre haz un respaldo antes**. Esta herramienta solo mueve **tus propias partidas** entre copias del juego que **compraste**; no incluye ni facilita juegos ni archivos con derechos de autor.

---

## 🇺🇸 English

Transfers **Kingdom Hearts HD 1.5+2.5 ReMIX** saves from the **Steam** version to the **native Nintendo Switch** version (not the Cloud Version). The save format is identical; Steam files only carry a `_WW` suffix (`KHIIFM_WW.png` → `KHIIFM.png`).

**Requirements:** a Switch running CFW (Atmosphère) with **JKSV** installed, the native Switch game, and your Steam saves.

**Steps:** save once in-game on the Switch → make a backup with JKSV → open this tool, pick your Steam save folder and the JKSV `.zip` → **Convertir** → copy the new `_steam.zip` next to the original on the SD card → **Restore** it in JKSV. KH1 and KH2 are tested; Re:CoM and Theater are experimental. Always keep your original backup.

## Licencia

MIT
