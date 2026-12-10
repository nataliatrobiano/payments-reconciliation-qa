import pandas as pd
from pathlib import Path

RAW = next(Path("data/raw").glob("*.csv"))
df = pd.read_csv(RAW)
print(df.shape)

sample = df.sample(n=20_000, random_state=42).sort_values("step")
Path("data/sample").mkdir(parents=True, exist_ok=True)
sample.to_csv("data/sample/paysim_sample.csv", index=False)
print("Muestra guardada:", sample.shape)
