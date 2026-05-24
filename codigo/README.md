# Carpeta `codigo/`

Scripts y notebooks de **automatización del pipeline EEG**.

## Contenido actual

| Archivo                       | Descripción                                                                 |
|-------------------------------|-----------------------------------------------------------------------------|
| `merge_eeg_eventos.py`        | Script de referencia para unir CSV de señales con TXT de eventos por timestamp, con la corrección int/float aplicada. |

## Convenciones

- Python ≥ 3.10, `pandas`, `numpy`.
- Entradas se asumen en `datos/raw/` (no versionadas).
- Salidas se escriben en `datos/procesado/` (no versionadas, ver `.gitignore`).
- Cualquier notebook nuevo debe documentar: parámetros de entrada, salidas, supuestos.

## Próximos scripts sugeridos

- `validar_cobertura_clases.py` — calcula % de filas con `Class` asignada y falla si es 0 %.
- `normalizar_timestamps.py` — utilidad independiente para alinear timestamps int/float.
- `competencia_baseline.ipynb` — notebook base para la competencia interuniversitaria.
