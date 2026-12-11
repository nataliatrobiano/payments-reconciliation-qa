import pandas as pd

from src.reconcile import conciliar


def _procesador():
    return pd.DataFrame({"tx_id": ["T1", "T2", "T3"], "amount": [100.0, 200.0, 300.0]})


def test_sin_diferencias_no_marca_nada():
    libro = _procesador().copy()
    assert len(conciliar(_procesador(), libro)) == 0


def test_detecta_operacion_faltante_en_libro():
    libro = _procesador().iloc[:2]
    res = conciliar(_procesador(), libro)
    assert list(res["tx_id"]) == ["T3"]
    assert list(res["defect_type"]) == ["faltante_en_libro"]


def test_detecta_monto_distinto():
    libro = _procesador().copy()
    libro.loc[1, "amount"] = 250.0
    res = conciliar(_procesador(), libro)
    assert list(res["tx_id"]) == ["T2"]
    assert list(res["defect_type"]) == ["monto_distinto"]


def test_detecta_duplicado_en_libro():
    libro = pd.concat([_procesador(), _procesador().iloc[[0]]], ignore_index=True)
    res = conciliar(_procesador(), libro)
    assert list(res["tx_id"]) == ["T1"]
    assert list(res["defect_type"]) == ["duplicado_en_libro"]


def test_detecta_operacion_sobrante_en_libro():
    extra = pd.DataFrame({"tx_id": ["T9"], "amount": [50.0]})
    libro = pd.concat([_procesador(), extra], ignore_index=True)
    res = conciliar(_procesador(), libro)
    assert list(res["defect_type"]) == ["sobrante_en_libro"]


def test_tolerancia_ignora_diferencias_de_centavos():
    libro = _procesador().copy()
    libro.loc[0, "amount"] = 100.004
    assert len(conciliar(_procesador(), libro)) == 0