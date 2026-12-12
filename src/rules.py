import pandas as pd

TIPOS_VALIDOS = ["CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"]


def nulos_en_columnas_clave(df, columnas):
    """Filas con algún nulo en las columnas indicadas."""
    return df[df[columnas].isna().any(axis=1)]


def ids_duplicados(df, columna="tx_id"):
    """Filas cuyo identificador aparece más de una vez."""
    return df[df.duplicated(subset=columna, keep=False)]


def montos_no_positivos(df):
    """Filas con monto menor o igual a cero."""
    return df[df["amount"] <= 0]


def tipos_invalidos(df, validos=TIPOS_VALIDOS):
    """Filas con un tipo de operación que no está en la lista permitida."""
    return df[~df["type"].isin(validos)]


def _signo(df):
    """CASH_IN suma al saldo; el resto de las operaciones resta."""
    return df["type"].map({"CASH_IN": 1}).fillna(-1)


def saldo_origen_incoherente(df, tolerancia=0.01):
    """Filas donde el saldo nuevo no es el saldo anterior más o menos el monto."""
    esperado = df["oldbalanceOrg"] + _signo(df) * df["amount"]
    diferencia = (df["newbalanceOrig"] - esperado).abs().round(2)
    return df[diferencia > tolerancia]


def debito_mayor_al_saldo(df):
    """Filas de débito cuyo monto es mayor que el saldo disponible."""
    es_debito = _signo(df) == -1
    return df[es_debito & (df["amount"] > df["oldbalanceOrg"])]