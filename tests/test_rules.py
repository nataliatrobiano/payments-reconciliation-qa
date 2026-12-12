import pandas as pd

from src.rules import (
    debito_mayor_al_saldo,
    ids_duplicados,
    montos_no_positivos,
    nulos_en_columnas_clave,
    saldo_origen_incoherente,
    tipos_invalidos,
)


def test_detecta_nulos_en_columnas_clave():
    df = pd.DataFrame({"a": [1, None, 3], "b": [1, 2, 3]})
    assert len(nulos_en_columnas_clave(df, ["a", "b"])) == 1


def test_no_marca_nulos_si_no_hay():
    df = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
    assert len(nulos_en_columnas_clave(df, ["a", "b"])) == 0


def test_detecta_ids_duplicados():
    df = pd.DataFrame({"tx_id": ["T1", "T2", "T2"]})
    assert len(ids_duplicados(df)) == 2


def test_detecta_montos_no_positivos():
    df = pd.DataFrame({"amount": [10.0, 0.0, -5.0]})
    assert len(montos_no_positivos(df)) == 2


def test_detecta_tipos_invalidos():
    df = pd.DataFrame({"type": ["PAYMENT", "REGALO"]})
    assert len(tipos_invalidos(df)) == 1


def test_cash_in_correcto_no_es_error_de_saldo():
    # El caso que antes daba un falso positivo
    df = pd.DataFrame({
        "type": ["CASH_IN"],
        "amount": [100.0],
        "oldbalanceOrg": [500.0],
        "newbalanceOrig": [600.0],
    })
    assert len(saldo_origen_incoherente(df)) == 0


def test_detecta_saldo_incoherente():
    df = pd.DataFrame({
        "type": ["PAYMENT"],
        "amount": [100.0],
        "oldbalanceOrg": [500.0],
        "newbalanceOrig": [450.0],
    })
    assert len(saldo_origen_incoherente(df)) == 1


def test_detecta_debito_mayor_al_saldo():
    df = pd.DataFrame({
        "type": ["TRANSFER"],
        "amount": [900.0],
        "oldbalanceOrg": [100.0],
    })
    assert len(debito_mayor_al_saldo(df)) == 1


def test_debito_dentro_del_saldo_no_se_marca():
    df = pd.DataFrame({
        "type": ["PAYMENT"],
        "amount": [50.0],
        "oldbalanceOrg": [100.0],
    })
    assert len(debito_mayor_al_saldo(df)) == 0


def test_cash_in_no_cuenta_como_debito():
    df = pd.DataFrame({
        "type": ["CASH_IN"],
        "amount": [900.0],
        "oldbalanceOrg": [100.0],
    })
    assert len(debito_mayor_al_saldo(df)) == 0


def test_diferencia_de_un_centavo_no_es_error_de_saldo():
    df = pd.DataFrame({
        "type": ["CASH_IN"],
        "amount": [317393.38],
        "oldbalanceOrg": [8906617.38],
        "newbalanceOrig": [9224010.75],
    })
    assert len(saldo_origen_incoherente(df)) == 0