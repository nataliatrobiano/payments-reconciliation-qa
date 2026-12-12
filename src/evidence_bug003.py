import pandas as pd

from src.rules import saldo_origen_incoherente

fila = pd.DataFrame({
    "type": ["CASH_IN"],
    "amount": [100.0],
    "oldbalanceOrg": [500.0],
    "newbalanceOrig": [600.0],
})

regla_inicial = (fila["oldbalanceOrg"] - fila["amount"] - fila["newbalanceOrig"]).abs() > 0.01
print("Regla inicial marca error:", bool(regla_inicial.iloc[0]))
print("Regla corregida marca error:", len(saldo_origen_incoherente(fila)) > 0)