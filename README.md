# Colaboración EEG México – Colombia

Repositorio de evidencias técnicas, automatización y documentación derivado de la
colaboración entre **UNIMINUTO (Colombia)** y el **Tecnológico de Estudios Superiores
de Ecatepec (México)** en el marco de un proyecto de procesamiento de señales
electroencefalográficas (EEG) multicanal.

> Participante: **Alejandra Montaña Acevedo** — UNIMINUTO
> Foco del aporte: **automatización del pipeline EEG + consolidación de repositorio**

---

## 1. Cómo nació esta colaboración

El proyecto original es liderado por el equipo del **Tecnológico de Estudios Superiores
de Ecatepec (México)**, que viene trabajando con datasets EEG multicanal orientados a
clasificación de movimientos (izquierda / derecha / empujar / jalar).

Durante una articulación académica entre Colombia y México, fui **anexada al proyecto
como colaboradora técnica** para apoyar específicamente en:

- la **automatización** del flujo de lectura y emparejamiento de archivos CSV de
  señales EEG con archivos TXT de eventos,
- la **organización del repositorio** académico (estructura, evidencias, código,
  documentación),
- la preparación de una **base técnica reutilizable** para una futura
  **competencia interuniversitaria** entre estudiantes de ambos países durante el
  próximo semestre.

Mi participación **no abarca** la ejecución completa del análisis neurofisiológico ni
una validación clínica del modelo. Se enfoca en dejar una base trazable, automatizada
y documentada sobre la que otros equipos puedan trabajar.

---

## 2. Datasets, código y publicación (Kaggle)

El trabajo está publicado en Kaggle. Dos artefactos están directamente vinculados a
esta colaboración:

### 2.1 Dataset oficial (con autoría compartida)

- **Raw multichannel brainwave dataset**
  <https://www.kaggle.com/datasets/griseldacortes/raw-multichannel-brainwave-dataset/data>
- **DOI citable:** <https://doi.org/10.34740/kaggle/dsv/16284290>
- **Autoría:** Griselda Cortés (TES Ecatepec, México) y
  **Alejandra Montaña Acevedo (UNIMINUTO, Colombia)**.

> Este es el dataset que debe citarse en cualquier trabajo derivado.

#### Cómo citar (formato breve)

```
Cortés, G.; Montaña Acevedo, A. (2026). Raw multichannel brainwave dataset.
Kaggle. https://doi.org/10.34740/kaggle/dsv/16284290
```

### 2.2 Notebook de automatización

- **Notebook (Alejandra Montaña):**
  <https://www.kaggle.com/code/alejandramontana/notebookf9575a2f76>

Es el notebook donde vive la lógica de automatización del emparejamiento CSV ↔ TXT
descrita en este repositorio. La versión local equivalente está en
`codigo/merge_eeg_eventos.py` con la corrección int/float ya aplicada.

### 2.3 Dataset previo de referencia

- **EEG 25-1** — <https://www.kaggle.com/datasets/griseldacortes/eeg-25-1>
- Notebooks asociados — <https://www.kaggle.com/datasets/griseldacortes/eeg-25-1/code>

> Si se publican nuevos datasets o notebooks relacionados con esta colaboración,
> deben agregarse en la sección [Enlaces Kaggle adicionales](#5-enlaces-kaggle-adicionales).

---

## 3. Estructura del repositorio

```
.
├── index.html              # Informe HTML imprimible de la colaboración
├── README.md               # Este documento
├── imagenes/               # Capturas, fotos del equipo, evidencias visuales
│   ├── Colabo_kaggle.png       # Evidencia Kaggle (autoría + dataset)
│   ├── salida_automatizacion_01.png
│   └── n8n_flujo.png           # Captura del canvas n8n
├── codigo/                 # Scripts y notebooks de automatización EEG
├── n8n/                    # Workflow n8n exportado + documentación
│   └── flujo_eeg_automatizacion.json
├── datos/                  # Referencias y muestras pequeñas (NO subir datasets pesados)
└── docs/                   # Documentación técnica adicional
    └── evidencias/         # Logs, tablas de salida, hallazgos
```

> El informe `index.html` está pensado para abrirse localmente o imprimirse a PDF.
> Las imágenes referenciadas allí (`imagenes/repositorio.png`, `imagenes/codigo.png`,
> `imagenes/equipo.png`) deben subirse a la carpeta `imagenes/` con esos nombres
> exactos para que el informe las muestre sin tener que editar el HTML.

---

## 4. Cómo subir imágenes al proyecto

1. Copiar las fotografías / capturas dentro de la carpeta `imagenes/`.
2. Usar nombres en minúsculas, sin espacios ni tildes
   (`repositorio.png`, `codigo.png`, `equipo.png`, `sesion_trabajo_01.jpg`, etc.).
3. Mantener un tamaño razonable (preferiblemente < 2 MB por imagen).
4. Si la imagen es referenciada desde `index.html`, conservar el nombre que ya está
   en el HTML para no romper las referencias.
5. Hacer commit y push:

```bash
git add imagenes/
git commit -m "docs(imagenes): agregar evidencias visuales de la colaboración EEG"
git push
```

Para evidencias que **no** deben aparecer en el informe público (datos personales,
información sensible), guardarlas fuera del repositorio o agregarlas al `.gitignore`.

---

## 5. Enlaces Kaggle adicionales

| Recurso | Enlace | Notas |
|---|---|---|
| Raw multichannel brainwave dataset | <https://www.kaggle.com/datasets/griseldacortes/raw-multichannel-brainwave-dataset/data> | **Dataset oficial** · autoría Cortés + Montaña |
| DOI del dataset                    | <https://doi.org/10.34740/kaggle/dsv/16284290> | Identificador citable |
| Notebook de automatización         | <https://www.kaggle.com/code/alejandramontana/notebookf9575a2f76> | Notebook publicado por Alejandra Montaña |
| Workflow n8n (local)               | [`n8n/flujo_eeg_automatizacion.json`](./n8n/flujo_eeg_automatizacion.json) | Orquestación Google Drive + Sheets |
| EEG 25-1 (dataset previo)          | <https://www.kaggle.com/datasets/griseldacortes/eeg-25-1> | Referencia histórica |
| EEG 25-1 (code)                    | <https://www.kaggle.com/datasets/griseldacortes/eeg-25-1/code> | Notebooks asociados al dataset previo |
| *(pendiente)*                      | —      | Agregar aquí nuevos datasets / notebooks de la competencia |

---

## 6. Estado técnico actual

Resumen del último ejecutado de automatización (ver detalle en `index.html`):

- Se procesaron **8 archivos CSV** correctamente.
- Se generaron los archivos de salida `*_All_Outliers.csv`.
- **Hallazgo crítico:** la columna `Class` quedó en **0 filas asignadas** para todos
  los archivos. La causa probable es una diferencia de tipos (int vs float) en los
  timestamps usados como clave del `merge`.
- Advertencia registrada:
  `UserWarning: You are merging on int and float columns where the float values are not equal to their int representation.`

### Próximos pasos

1. Normalizar timestamps (`pd.to_numeric` + `round`) antes del `merge`.
2. Aplicar tolerancia temporal (`merge_asof`) cuando los timestamps no coincidan exacto.
3. Validar cobertura de clases tras cada ejecución (bloquear entregas con 0 % de cobertura).
4. Documentar el notebook/script para que otros equipos puedan reproducirlo.

---

## 7. Créditos

- **Liderazgo del proyecto:** Griselda Cortés — Tecnológico de Estudios Superiores
  de Ecatepec (México).
- **Coautoría del dataset y colaboración técnica:**
  **Alejandra Montaña Acevedo** — UNIMINUTO (Colombia).
- **Dataset oficial publicado:**
  Cortés, G.; Montaña Acevedo, A. (2026). *Raw multichannel brainwave dataset*.
  Kaggle. <https://doi.org/10.34740/kaggle/dsv/16284290>
- **Notebook de automatización (autora):** Alejandra Montaña —
  <https://www.kaggle.com/code/alejandramontana/notebookf9575a2f76>

---

## 8. Licencia y uso

Este repositorio agrupa material académico de evidencia. Antes de reutilizar
datasets, código o imágenes provenientes de terceros, revisar la licencia
correspondiente en Kaggle y obtener autorización del equipo de Ecatepec cuando
aplique.
