# Hallazgos — corrida de automatización 01

## Resumen

- **CSV procesados:** 8
- **Filas totales generadas:** correctas en todos los archivos
- **Filas con `Class` asignada:** 0 en todos los archivos ← *problema crítico*
- **Advertencia:** mezcla de columnas int y float en el merge

## Tabla de salida (extracto)

| CSV procesado                         | TXT asociado                       | Filas | Filas con Class | Archivo de salida                                |
|---------------------------------------|------------------------------------|-------|-----------------|--------------------------------------------------|
| derecha 1ra_Cano 1.csv                | Python_Izquierda y Derecha.txt     | 565   | 0               | derecha_1ra_Cano_1_All_Outliers.csv              |
| derecha 2da_Villanueva 1.csv          | Python_Izquierda y Derecha.txt     | 49    | 0               | derecha_2da_Villanueva_1_All_Outliers.csv        |
| empujar 2da_Villanueva 1.csv          | Python_Empujar y Jalar.txt         | 226   | 0               | empujar_2da_Villanueva_1_All_Outliers.csv        |
| jalar 2da_Villanueva 1.csv            | Python_Empujar y Jalar.txt         | 397   | 0               | jalar_2da_Villanueva_1_All_Outliers.csv          |
| izquierda 1ra_Cano 1.csv              | Python_Izquierda y Derecha.txt     | 106   | 0               | izquierda_1ra_Cano_1_All_Outliers.csv            |
| jalar 1ra_Cano 1.csv                  | Python_Empujar y Jalar.txt         | 35    | 0               | jalar_1ra_Cano_1_All_Outliers.csv                |
| empujar 1ra_Cano 1.csv                | Python_Empujar y Jalar.txt         | 235   | 0               | empujar_1ra_Cano_1_All_Outliers.csv              |
| izquierda 2da_Villanueva 1.csv        | Python_Izquierda y Derecha.txt     | 17    | 0               | izquierda_2da_Villanueva_1_All_Outliers.csv      |

## Advertencia registrada

```
UserWarning: You are merging on int and float columns where the float values are
not equal to their int representation.
df_merged = df.merge(...)
```

## Evidencia (recomendación + recomendación)

- **Evidencia:** ningún registro recibió etiqueta `Class` tras el `merge`, pese
  a que ambas tablas contenían marca temporal. Los archivos se generaron, pero
  con la columna objetivo vacía.
- **Recomendación:**
  1. Normalizar timestamps (`pd.to_numeric` + `round(3)`).
  2. Probar `pd.merge_asof` con tolerancia.
  3. Validar cobertura de clases (`% notna(Class)`) y bloquear entregas si es 0 %.
  4. Aplicar la corrección incluida en `codigo/merge_eeg_eventos.py`.
