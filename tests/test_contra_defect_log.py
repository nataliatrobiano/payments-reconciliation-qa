import pandas as pd

from src.reconcile import conciliar


def test_detecta_exactamente_los_defectos_inyectados():
    procesador = pd.read_csv("data/sample/processor_sample.csv")
    libro = pd.read_csv("data/sample/ledger_sample.csv")
    log = pd.read_csv("data/sample/defect_log.csv")

    detectados = conciliar(procesador, libro)

    esperados = set(zip(log["tx_id"], log["defect_type"]))
    encontrados = set(zip(detectados["tx_id"], detectados["defect_type"]))

    assert esperados - encontrados == set(), "Defectos que no se detectaron"
    assert encontrados - esperados == set(), "Falsas alarmas"