import pandas as pd


def conciliar(procesador, libro, tolerancia=0.01):
    """Compara el procesador de pagos contra el libro contable.

    Devuelve una tabla con una fila por cada diferencia encontrada.
    """
    ids_procesador = set(procesador["tx_id"])
    ids_libro = set(libro["tx_id"])

    faltantes = sorted(ids_procesador - ids_libro)
    sobrantes = sorted(ids_libro - ids_procesador)

    conteo = libro["tx_id"].value_counts()
    conteo = conteo[conteo > 1]
    duplicados = sorted(conteo.index)

    # Para comparar montos usamos una sola copia de cada operación del libro
    unico = libro.drop_duplicates(subset="tx_id", keep="first")
    comparado = procesador[["tx_id", "amount"]].merge(
        unico[["tx_id", "amount"]], on="tx_id", suffixes=("_procesador", "_libro")
    )
    distintos = comparado[
        (comparado["amount_procesador"] - comparado["amount_libro"]).abs() > tolerancia
    ]

    partes = [
        pd.DataFrame({
            "tx_id": faltantes,
            "defect_type": "faltante_en_libro",
            "detalle": "está en el procesador y no en el libro",
        }),
        pd.DataFrame({
            "tx_id": sobrantes,
            "defect_type": "sobrante_en_libro",
            "detalle": "está en el libro y no en el procesador",
        }),
        pd.DataFrame({
            "tx_id": duplicados,
            "defect_type": "duplicado_en_libro",
            "detalle": [f"aparece {conteo[t]} veces en el libro" for t in duplicados],
        }),
        pd.DataFrame({
            "tx_id": list(distintos["tx_id"]),
            "defect_type": "monto_distinto",
            "detalle": [
                f"procesador {a:.2f} vs libro {b:.2f}"
                for a, b in zip(distintos["amount_procesador"], distintos["amount_libro"])
            ],
        }),
    ]
    return pd.concat(partes, ignore_index=True)