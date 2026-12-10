import pandas as pd

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)

df = pd.read_csv("data/sample/paysim_sample.csv")

print("Forma:", df.shape)
print("\nNulos por columna:")
print(df.isna().sum())
print("\nFilas duplicadas:", df.duplicated().sum())
print("\nTipos de operación:")
print(df["type"].value_counts())
print("\nFraude:")
print(df["isFraud"].value_counts())
print("\nMontos menores o iguales a cero:", (df["amount"] <= 0).sum())

# CASH_IN suma al saldo; el resto lo resta
signo = df["type"].map({"CASH_IN": 1}).fillna(-1)
df["saldo_esperado"] = df["oldbalanceOrg"] + signo * df["amount"]
df["diff_orig"] = df["newbalanceOrig"] - df["saldo_esperado"]
mal = df[df["diff_orig"].abs() > 0.01]
print("\nSaldos de origen que no cierran:", len(mal))
print(mal["type"].value_counts())

debito = signo == -1
excede = df[debito & (df["amount"] > df["oldbalanceOrg"])]
print("\nOperaciones de débito con monto mayor al saldo:", len(excede))
print(excede["type"].value_counts())
print(excede[["step", "type", "amount", "oldbalanceOrg", "newbalanceOrig", "isFraud"]].head(10))