import pandas as pd

from src import rules

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)

df = pd.read_csv("data/sample/processor_sample.csv")

debito = rules.debito_mayor_al_saldo(df)
saldo = rules.saldo_origen_incoherente(df)

columnas = ["tx_id", "type", "amount", "oldbalanceOrg", "newbalanceOrig", "isFraud"]

print("BUG-001: débitos con monto mayor al saldo:", len(debito))
print(debito[columnas].head(5).to_string(index=False))
print("De esos, marcados como fraude:", int(debito["isFraud"].sum()))

print("\nBUG-002: saldos incoherentes:", len(saldo))
print(saldo[columnas].head(5).to_string(index=False))

en_ambos = len(set(debito["tx_id"]) & set(saldo["tx_id"]))
solo_saldo = saldo[~saldo["tx_id"].isin(debito["tx_id"])]
print("\nSaldos incoherentes que además son débitos mayores al saldo:", en_ambos)
print("Saldos incoherentes que NO son débitos mayores al saldo:", len(solo_saldo))
print(solo_saldo[columnas].head(5).to_string(index=False))