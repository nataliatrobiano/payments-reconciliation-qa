import numpy as np
import pandas as pd

SEED = 42
rng = np.random.default_rng(SEED)

processor = pd.read_csv("data/sample/paysim_sample.csv")
processor.insert(0, "tx_id", [f"TX{i:06d}" for i in range(1, len(processor) + 1)])
processor.to_csv("data/sample/processor_sample.csv", index=False)

columnas = ["tx_id", "step", "type", "amount", "nameOrig", "nameDest"]
ledger = processor[columnas].copy()

n = len(ledger)
n_faltantes = int(n * 0.01)
n_montos = int(n * 0.01)
n_duplicados = int(n * 0.005)

orden = rng.permutation(n)
faltantes = orden[:n_faltantes]
montos = orden[n_faltantes:n_faltantes + n_montos]
duplicados = orden[n_faltantes + n_montos:n_faltantes + n_montos + n_duplicados]

log = pd.concat([
    pd.DataFrame({"tx_id": ledger.iloc[faltantes]["tx_id"].values, "defect_type": "faltante_en_libro"}),
    pd.DataFrame({"tx_id": ledger.iloc[montos]["tx_id"].values, "defect_type": "monto_distinto"}),
    pd.DataFrame({"tx_id": ledger.iloc[duplicados]["tx_id"].values, "defect_type": "duplicado_en_libro"}),
], ignore_index=True)

# Aplicar los defectos al libro contable
factores = rng.uniform(1.05, 1.50, size=n_montos)
ledger.iloc[montos, ledger.columns.get_loc("amount")] = (
    ledger.iloc[montos]["amount"].values * factores
).round(2)
copias = ledger.iloc[duplicados]
ledger = ledger.drop(ledger.index[faltantes])
ledger = pd.concat([ledger, copias], ignore_index=True)

ledger.to_csv("data/sample/ledger_sample.csv", index=False)
log.to_csv("data/sample/defect_log.csv", index=False)

print("Procesador:", len(processor), "operaciones")
print("Libro contable:", len(ledger), "operaciones")
print(log["defect_type"].value_counts())