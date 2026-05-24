# Carpeta `datos/`

Espacio para **referencias y muestras pequeñas** del proyecto EEG.

> **No se suben datasets crudos completos al repositorio.** Los archivos pesados
> (CSV de señales EEG, EDF, BDF, FIF, MAT, etc.) deben permanecer fuera del repo o
> bajo `datos/raw/`, que está incluido en `.gitignore`.

## Organización sugerida

```
datos/
├── raw/                    # Datos crudos (NO versionados)
│   ├── csv/                # CSV originales por sesión / participante
│   └── txt/                # TXT de eventos asociados
├── procesado/              # Salidas del pipeline (NO versionadas)
└── muestra/                # Muestras pequeñas (sí versionadas) para pruebas
    ├── sample_derecha.csv
    └── sample_eventos.txt
```

## De dónde vienen los datos

El dataset oficial está publicado en Kaggle con autoría compartida (Griselda Cortés
y Alejandra Montaña Acevedo):

- **Raw multichannel brainwave dataset**
  <https://www.kaggle.com/datasets/griseldacortes/raw-multichannel-brainwave-dataset/data>
- **DOI:** <https://doi.org/10.34740/kaggle/dsv/16284290>

Para descargarlo localmente:

```bash
kaggle datasets download -d griseldacortes/raw-multichannel-brainwave-dataset -p datos/raw --unzip
```

Dataset previo (referencia histórica, no oficial para esta colaboración):

```bash
kaggle datasets download -d griseldacortes/eeg-25-1 -p datos/raw_eeg25-1 --unzip
```

(Requiere `pip install kaggle` y tu `kaggle.json` configurado.)

## Cómo citar

```
Cortés, G.; Montaña Acevedo, A. (2026). Raw multichannel brainwave dataset.
Kaggle. https://doi.org/10.34740/kaggle/dsv/16284290
```
