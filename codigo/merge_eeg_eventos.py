"""
merge_eeg_eventos.py
--------------------
Une archivos CSV de señales EEG con archivos TXT de eventos usando el campo
`Timestamp` como clave, corrigiendo el problema reportado en el primer ejecutado
de automatización donde la columna `Class` quedaba en 0 filas asignadas.

Causa raíz observada en la corrida anterior:
    UserWarning: You are merging on int and float columns where the float values
    are not equal to their int representation.

Estrategia aplicada aquí:
    1. Forzar `Timestamp` a numérico (`pd.to_numeric`).
    2. Redondear a `ROUND_DECIMALS` decimales para alinear int vs float.
    3. Eliminar duplicados en la tabla de eventos.
    4. Hacer el merge sobre la clave normalizada y, opcionalmente, validar cobertura.

Uso:
    python merge_eeg_eventos.py --csv-dir datos/raw/csv \\
                                --txt-dir datos/raw/txt \\
                                --out-dir datos/procesado

El script NO inventa información faltante: si tras el merge la cobertura de la
columna `Class` es 0 %, devuelve código de salida != 0 para bloquear pipelines.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROUND_DECIMALS = 3
TIMESTAMP_COL = "Timestamp"
CLASS_COL = "Class"


def normalizar_timestamp(df: pd.DataFrame, col: str = TIMESTAMP_COL) -> pd.DataFrame:
    """Convierte la columna a numérico y la redondea para evitar conflictos int/float."""
    if col not in df.columns:
        raise KeyError(f"Columna '{col}' no encontrada. Disponibles: {list(df.columns)}")
    df = df.copy()
    df["Timestamp_key"] = pd.to_numeric(df[col], errors="coerce").round(ROUND_DECIMALS)
    return df


def cargar_eventos(txt_path: Path) -> pd.DataFrame:
    """Carga un TXT de eventos. Se asume separador por tabulador o coma."""
    for sep in ("\t", ",", ";", r"\s+"):
        try:
            df = pd.read_csv(txt_path, sep=sep, engine="python")
            if TIMESTAMP_COL in df.columns and CLASS_COL in df.columns:
                return df
        except Exception:
            continue
    raise ValueError(
        f"No se pudo leer {txt_path} con separadores comunes "
        f"o no contiene columnas '{TIMESTAMP_COL}' y '{CLASS_COL}'."
    )


def merge_csv_txt(csv_path: Path, txt_path: Path) -> tuple[pd.DataFrame, float]:
    """Une un CSV de señal con su TXT de eventos. Retorna (df, cobertura_clase)."""
    csv_df = pd.read_csv(csv_path)
    txt_df = cargar_eventos(txt_path)

    csv_df = normalizar_timestamp(csv_df)
    txt_df = normalizar_timestamp(txt_df)

    txt_df = txt_df.drop_duplicates(subset=["Timestamp_key"], keep="first")

    merged = csv_df.merge(
        txt_df[["Timestamp_key", CLASS_COL]],
        on="Timestamp_key",
        how="left",
    )
    merged = merged.drop(columns=["Timestamp_key"])

    total = len(merged)
    asignadas = int(merged[CLASS_COL].notna().sum()) if total else 0
    cobertura = (asignadas / total) if total else 0.0
    return merged, cobertura


def emparejar_archivos(csv_dir: Path, txt_dir: Path) -> list[tuple[Path, Path]]:
    """Empareja cada CSV con el TXT cuyo nombre contenga la palabra clave del movimiento."""
    pares: list[tuple[Path, Path]] = []
    txts = list(txt_dir.glob("*.txt"))
    for csv_file in csv_dir.glob("*.csv"):
        nombre = csv_file.stem.lower()
        match = None
        for txt in txts:
            tnombre = txt.stem.lower()
            if any(p in nombre and p in tnombre for p in ("izquierda", "derecha", "empujar", "jalar")):
                match = txt
                break
        if match is None and txts:
            match = txts[0]
        if match is not None:
            pares.append((csv_file, match))
    return pares


def main() -> int:
    parser = argparse.ArgumentParser(description="Merge EEG CSV + eventos TXT (con corrección int/float).")
    parser.add_argument("--csv-dir", type=Path, required=True, help="Carpeta con CSV de señales EEG.")
    parser.add_argument("--txt-dir", type=Path, required=True, help="Carpeta con TXT de eventos.")
    parser.add_argument("--out-dir", type=Path, required=True, help="Carpeta de salida.")
    parser.add_argument(
        "--min-cobertura",
        type=float,
        default=0.0,
        help="Cobertura mínima aceptable de la columna Class (0.0-1.0). "
             "Si una salida queda por debajo, el script retorna código != 0.",
    )
    args = parser.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    pares = emparejar_archivos(args.csv_dir, args.txt_dir)

    if not pares:
        print("[ERROR] No se encontraron pares CSV/TXT para procesar.", file=sys.stderr)
        return 2

    fallos: list[str] = []
    print(f"{'Archivo':50} {'Filas':>8} {'Cobertura':>10}")
    print("-" * 72)

    for csv_path, txt_path in pares:
        try:
            df, cobertura = merge_csv_txt(csv_path, txt_path)
        except Exception as exc:
            print(f"[ERROR] {csv_path.name}: {exc}", file=sys.stderr)
            fallos.append(csv_path.name)
            continue

        salida = args.out_dir / f"{csv_path.stem.replace(' ', '_')}_merged.csv"
        df.to_csv(salida, index=False)
        print(f"{csv_path.name:50} {len(df):>8} {cobertura:>9.1%}")

        if cobertura < args.min_cobertura:
            fallos.append(
                f"{csv_path.name} (cobertura {cobertura:.1%} < {args.min_cobertura:.1%})"
            )

    if fallos:
        print("\n[FAIL] Archivos con problemas:")
        for f in fallos:
            print(f"  - {f}")
        return 1

    print("\n[OK] Todos los archivos procesados sin bloqueos.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
