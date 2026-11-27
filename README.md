# KH Steam → Switch

Pasa tus partidas de **Kingdom Hearts HD 1.5+2.5 ReMIX** de **Steam (PC)** a la versión **nativa de Nintendo Switch** en unos cuantos clics.

> 🇺🇸 *English summary at the bottom.*

## ¿Cómo funciona?

La versión nativa de Switch usa el mismo formato de guardado que la de PC. La única diferencia es el nombre del archivo:

| Steam (PC) | Nintendo Switch | Juego | Estado |
|---|---|---|---|
| `KHIIFM_WW.png` | `KHIIFM.png` | Kingdom Hearts II Final Mix | ✅ Probado |
| `KHFM_WW.png` | `KHFM.png` | Kingdom Hearts Final Mix | ⚠️ Experimental |
| `KHReCoM_WW.png` | `KHReCoM.png` | Re:Chain of Memories | ⚠️ Experimental |
| `KHFM_Theater_WW.png` | `KHFM_Theater.png` | KH Final Mix (Theater) | ⚠️ Experimental |

La herramienta toma tu partida de Steam, la mete con el nombre correcto en un respaldo de **JKSV** y genera un `.zip` nuevo listo para restaurar. Los archivos propios de la Switch (`KH1.5+2.5_system.png`, `config1525.dat` y `.nx_save_meta.bin`) no se tocan.

## Requisitos

- Nintendo Switch con CFW (Atmosphère) y [JKSV](https://github.com/J-D-K/JKSV)
- Kingdom Hearts HD 1.5+2.5 ReMIX **nativo** en la Switch (no la versión Cloud)
- Tus partidas de la versión de Steam

## Uso

### 1. Haz un respaldo en la Switch
1. Abre KH 1.5+2.5 en la Switch, entra al juego que quieres pasar y **guarda una vez**.
2. Abre JKSV, entra a tu usuario y luego a *KINGDOM HEARTS HD 1.5+2.5 ReMIX*, y crea un respaldo nuevo.
3. Pasa ese `.zip` a tu PC. Está en `sd:/JKSV/KINGDOM HEARTS.../`.

### 2. Convierte
1. Descarga `KH-Steam-to-Switch.exe` desde [Releases](../../releases) y ábrelo.
2. **Carpeta de Steam:** normalmente se detecta sola. Si no, búscala en
   `Documentos\My Games\KINGDOM HEARTS HD 1.5+2.5 ReMIX\Steam\<número>`
3. **Respaldo de JKSV:** elige el `.zip` del paso anterior.
4. Marca los juegos que quieres pasar y pulsa **Convertir**.

Se crea un archivo `<nombre>_steam.zip` junto al original. El original no se modifica.

### 3. Restaura en la Switch
1. Copia el `_steam.zip` a la SD, en la **misma carpeta** de JKSV donde estaba el original.
2. En JKSV, selecciona ese respaldo y elige **Restore**.
3. Abre el juego y carga tu partida. 🎉

Si algo sale mal, restaura el respaldo original y todo vuelve como estaba.

## Desde código (Python 3.9+)

```bash
python kh_steam_to_switch.py              # abre la ventana
python kh_steam_to_switch.py --backup "respaldo.zip" --games KHIIFM
python kh_steam_to_switch.py --steam "ruta\Steam\7656..." --backup "respaldo.zip" --games KHIIFM KHFM
```

No necesita dependencias externas.

## Problemas comunes

- **"No se puede renombrar... Acceso denegado"** al editar el zip a mano: abriste el zip desde una carpeta temporal. Cópialo primero al Escritorio o a la SD.
- **JKSV no ve el respaldo:** tiene que ser `.zip` (no `.rar`), y en la raíz deben estar la carpeta del juego y `.nx_save_meta.bin`, sin carpetas extra. Esta herramienta ya lo genera así.
- **La partida sale como dañada:** restaura el respaldo original y [abre un issue](../../issues) con el juego que intentaste pasar.

## Aviso

Proyecto no oficial y sin relación con Square Enix, Disney, Nintendo ni Valve. Úsalo bajo tu propio riesgo y **siempre haz un respaldo antes**. Solo sirve para pasar partidas de juegos que ya compraste.

---

## English

Transfers **Kingdom Hearts HD 1.5+2.5 ReMIX** saves from the **Steam** version to the **native Nintendo Switch** version. The save format is the same; Steam files only carry a `_WW` suffix (`KHIIFM_WW.png` → `KHIIFM.png`). The tool injects your Steam save into a **JKSV** backup `.zip` and writes a new `_steam.zip` that you can **Restore** from JKSV. KH2 is tested; the other games are experimental. Always back up first.

## Licencia

MIT
