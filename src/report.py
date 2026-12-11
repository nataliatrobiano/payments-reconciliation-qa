from pathlib import Path

import pandas as pd

from src import rules
from src.reconcile import conciliar

UMBRAL = 0.99


def main():
    procesador = pd.read_csv("data/sample/processor_sample.csv")
    libro = pd.read_csv("data/sample/ledger_sample.csv")
    log = pd.read_csv("data/sample/defect_log.csv")

    dif = conciliar(procesador, libro)
    total = len(procesador)
    con_diferencia = dif[dif["tx_id"].isin(procesador["tx_id"])]["tx_id"].nunique()
    pct = 1 - con_diferencia / total
    resultado = "APROBADO" if pct >= UMBRAL else "NO APROBADO"

    esperados = set(zip(log["tx_id"], log["defect_type"]))
    encontrados = set(zip(dif["tx_id"], dif["defect_type"]))
    detectados_ok = len(esperados & encontrados)
    falsas_alarmas = len(encontrados - esperados)

    claves = ["tx_id", "type", "amount", "nameOrig", "nameDest"]
    controles = {
        "Nulos en columnas clave": len(rules.nulos_en_columnas_clave(procesador, claves)),
        "Identificadores duplicados": len(rules.ids_duplicados(procesador)),
        "Montos menores o iguales a cero": len(rules.montos_no_positivos(procesador)),
        "Tipos de operación inválidos": len(rules.tipos_invalidos(procesador)),
        "Saldo de origen incoherente": len(rules.saldo_origen_incoherente(procesador)),
        "Débito mayor al saldo disponible": len(rules.debito_mayor_al_saldo(procesador)),
    }

    lineas = [
        "# Informe de conciliación y calidad de datos",
        "",
        "## Resumen",
        f"- Operaciones en el procesador: {total}",
        f"- Operaciones en el libro contable: {len(libro)}",
        f"- Operaciones del procesador con alguna diferencia: {con_diferencia}",
        f"- Porcentaje conciliado: {pct:.2%} (umbral de aprobación: {UMBRAL:.0%})",
        f"- Resultado: **{resultado}**",
        "",
        "## Diferencias por tipo",
        "| Tipo | Cantidad |",
        "|---|---|",
    ]
    for tipo, cantidad in dif["defect_type"].value_counts().items():
        lineas.append(f"| {tipo} | {cantidad} |")
    lineas += [
        "",
        "## Verificación contra el registro de defectos inyectados",
        f"- Defectos inyectados: {len(esperados)}",
        f"- Detectados correctamente: {detectados_ok}",
        f"- Falsas alarmas: {falsas_alarmas}",
        "",
        "## Calidad de los datos del procesador",
        "| Control | Casos | % del total |",
        "|---|---|---|",
    ]
    for nombre, casos in controles.items():
        lineas.append(f"| {nombre} | {casos} | {casos / total:.2%} |")

    Path("reports").mkdir(exist_ok=True)
    Path("reports/informe_conciliacion.md").write_text("\n".join(lineas) + "\n", encoding="utf-8")
    dif.to_csv("reports/diferencias.csv", index=False)
    print("\n".join(lineas))


if __name__ == "__main__":
    main()