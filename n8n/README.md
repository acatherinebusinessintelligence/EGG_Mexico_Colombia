# Orquestación n8n — EEG_Automatizado

Workflow de automatización del pipeline EEG entre **Google Drive**, **Google Sheets**
y procesamiento JavaScript embebido en nodos Code.

- **Archivo exportado:** [`flujo_eeg_automatizacion.json`](./flujo_eeg_automatizacion.json)
- **Nombre del workflow:** `EEG_Automatizado`
- **Estado al exportar:** inactivo (`"active": false`)

---

## 1. Qué hace el flujo

Automatiza el ciclo completo de procesamiento de señales EEG por sujeto:

1. Detecta carpetas de sujetos en Google Drive (`02_raw_data`).
2. Busca los 4 archivos requeridos por sujeto: `LeftRight.csv`, `LeftRight.txt`, `PullPush.csv`, `PullPush.txt`.
3. Consulta la hoja de control (`hoja_control`) para construir un ID canónico: `YYYY_DDD_NNNN`.
4. Verifica si el sujeto ya fue procesado (evita duplicados).
5. Descarga los archivos, empareja señales CSV con eventos TXT por cercanía temporal.
6. Sube resultados a Google Drive (`03_processed`): archivos por clase y master `_Todos_noOutliers.csv`.

---

## 2. Diagrama del flujo

```
EEG01_ScheduleTrigger (cron)
        │
        ▼
EEG02_SearchSubjectFolder ──► Google Drive: 02_raw_data
        │
        ├──► EEG02A → EEG02B → EEG02C → BuildCanonicalId
        │         (Google Sheets: hoja_control)
        │                    │
        │                    ▼
        │         EEG02D_SearchMasterOutput → IF ya procesado → STOP
        │
        ├──► EEG03_SearchLeftRightFiles
        └──► EEG04_SearchPullPushFiles
                    │
                    ▼
         EEG05_Merge → EEG06_ValidateRequiredFiles
                    │
                    ▼
         EEG07_Expand → EEG08_DownloadFiles
                    │
                    ▼
         Tag CSV/TXT → Merge → Group → EEG10_RunMatchInJavaScript
                    │
        ┌───────────┴───────────┐
        ▼                       ▼
 EEG11_CreateProcessedFolder   EEG13_CombineAndCleanMatches
        │                       │
        ▼                       ├──► Master _Todos_noOutliers.csv
 EEG12_UploadMatchResults       └──► EEG16_SplitByClass → match/Left|Right|Push|Pull
```

---

## 3. Nodos principales

| Nodo | Función |
|------|---------|
| `EEG01_ScheduleTrigger` | Disparador programado (intervalo en minutos) |
| `EEG02_SearchSubjectFolder` | Lista carpetas en `02_raw_data` |
| `EEG02B_ReadControlSheet` | Lee consecutivo, fecha y horario desde Google Sheets |
| `EEG02C_BuildCanonicalId` | Genera ID canónico `año_díaDelAño_consecutivo` |
| `EEG02F_IF_AlreadyProcessed` | Evita reprocesar sujetos ya procesados |
| `EEG10_RunMatchInJavaScript` | Parse CSV + eventos TXT + match temporal (tolerancia 0.25 s) |
| `EEG13_CombineAndCleanMatches` | Filtra `matched=true`, excluye `neutral`, genera master |
| `EEG16_SplitByClass` | Separa en Left, Right, Push, Pull |
| `EEG19_UploadClassFiles` | Sube archivos finales a carpeta `match/` |

---

## 4. Integraciones

| Servicio | Uso | Credencial referenciada |
|----------|-----|-------------------------|
| Google Drive | Lectura de raw, escritura de processed | `automatizacionproyectoeeg` |
| Google Sheets | Hoja de control de sujetos | `automatizacionproyectoeeg` |
| JavaScript (Code) | Parse, match temporal, limpieza | — |

> Las credenciales en el JSON exportado son **solo referencias** (`id` + `name`).
> Debes reconfigurarlas al importar el workflow en otra instancia de n8n.

---

## 5. Cómo importar

1. Abrir n8n → **Workflows** → **Import from File**.
2. Seleccionar `flujo_eeg_automatizacion.json`.
3. Reconfigurar credenciales OAuth de Google Drive y Google Sheets.
4. Verificar IDs de carpetas y hoja de control (ver §6).
5. Activar el workflow cuando esté validado.

---

## 6. Recursos de Google referenciados

| Recurso | Nombre cacheado | Notas |
|---------|-----------------|-------|
| Carpeta raw | `02_raw_data` | Entrada de datos por sujeto |
| Carpeta processed | `03_processed` | Salida de archivos procesados |
| Hoja de control | `hoja_control` / "Respuestas de formulario 1" | Metadatos de sesión EEG |

> Los IDs concretos de carpetas y spreadsheet están en el JSON.
> Para un repo público, considera reemplazarlos por variables de entorno.

---

## 7. Auditoría de seguridad (2026-05-24)

| Hallazgo | Riesgo | Estado |
|----------|--------|--------|
| Credenciales OAuth con datos reales | Crítico | ✅ No presentes — solo `id` + `name` |
| Tokens / API keys hardcodeados | Crítico | ✅ No encontrados |
| Webhooks expuestos | Alto | ✅ No hay nodos webhook |
| `pinData` con datos de prueba | Medio | ✅ Vacío `{}` |
| IDs de Google Drive / Sheets | Medio | ⚠️ Presentes — mapean infraestructura |
| Acceso a formulario con metadatos | Medio | ⚠️ El flujo lee fecha/horario/consecutivo en runtime |

**Veredicto:** seguro para versionar en repo académico/privado.
**Rotación de credenciales:** no requerida por este export.

---

## 8. Captura del flujo

Guardar una captura del canvas de n8n como:

```
../imagenes/n8n_flujo.png
```

Esa imagen se muestra en la §9 del informe `index.html`.
