# Hallazgos de la exploración inicial

Muestra de 20.000 operaciones de PaySim (datos sintéticos).

## Lo que está bien
- Sin valores nulos en ninguna de las 11 columnas.
- Sin filas duplicadas.
- Sin montos menores o iguales a cero.

## Hallazgos
1. **Falsos positivos en mi primera regla de saldos.** La regla inicial (saldo anterior - monto = saldo nuevo) marcaba como error las operaciones CASH_IN, donde el saldo sube. La corregí: CASH_IN suma y el resto resta. Una prueba mal diseñada también es un defecto.
2. **El 59% de las operaciones no cierra en el saldo de origen.** 11.856 de 20.000. Por tipo: CASH_OUT 6.340, PAYMENT 3.610, TRANSFER 1.551, CASH_IN 314 y DEBIT 41.
3. **Operaciones de débito por un monto mayor al saldo disponible.** 11.335 casos (CASH_OUT 6.314, PAYMENT 3.435, TRANSFER 1.547 y DEBIT 39). En las 10 primeras filas inspeccionadas el saldo nuevo queda en 0 y no son fraude (isFraud = 0). Causa sin explicar, pendiente de investigar.
4. **El fraude es muy poco frecuente:** 37 operaciones de 20.000 (0,19%).conftest.py