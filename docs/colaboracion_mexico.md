# Colaboración México – Colombia (versión narrativa)

## Cómo entré al proyecto

El proyecto EEG es liderado originalmente por el equipo del **Tecnológico de
Estudios Superiores de Ecatepec (México)**. En el marco de una articulación
académica entre instituciones de México y Colombia, fui **anexada al proyecto
como colaboradora técnica desde UNIMINUTO** para apoyar específicamente la
parte de **automatización** y la **consolidación del repositorio académico**.

No entré a definir el protocolo experimental ni la adquisición de las señales:
mi rol fue habilitar que los datos ya capturados pudieran procesarse de manera
ordenada, trazable y reutilizable para otros equipos.

Como producto público de esta colaboración aparezco como **coautora** del dataset
oficial publicado en Kaggle:

- **Raw multichannel brainwave dataset**
  <https://www.kaggle.com/datasets/griseldacortes/raw-multichannel-brainwave-dataset/data>
- **DOI:** <https://doi.org/10.34740/kaggle/dsv/16284290>

Y como **autora** del notebook de automatización asociado:

- <https://www.kaggle.com/code/alejandramontana/notebookf9575a2f76>

## Qué aporté concretamente

1. **Automatización del emparejamiento** entre archivos CSV de señales EEG y
   archivos TXT de eventos por marca temporal.
2. **Organización del repositorio**: estructura de carpetas, README, separación
   entre código, datos, evidencias visuales y documentación.
3. **Documentación técnica** del primer ejecutado, incluyendo el hallazgo del
   problema int/float en los timestamps que dejaba la columna `Class` en 0 filas.
4. **Preparación de una base reutilizable** para una **competencia
   interuniversitaria** entre estudiantes de México y Colombia proyectada para
   el próximo semestre.

## Qué NO se incluye en mi aporte

- Validación clínica o neurofisiológica del modelo.
- Adquisición original de las señales EEG.
- Decisiones sobre el diseño experimental.

Esto se mantiene explícito por la regla del proyecto:
**no inventar información faltante** y **separar estrategia de táctica**.

## Próxima entrega

- Corregir el `merge` (ver `codigo/merge_eeg_eventos.py`).
- Subir las evidencias visuales a `imagenes/`.
- Definir reglas y dataset oficial de la competencia en
  `docs/competencia_proximo_sem.md`.
