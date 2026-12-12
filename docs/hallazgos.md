# Hallazgos de la exploración inicial

Muestra de 20.000 operaciones de PaySim (datos sintéticos).

## Lo que está bien
- Sin valores nulos en ninguna de las 11 columnas.
- Sin filas duplicadas.
- Sin montos menores o iguales a cero.

## Hallazgos
1. **Falsos positivos en mi primera regla de saldos.** La regla inicial (saldo anterior - monto = saldo nuevo) marcaba como error las operaciones CASH_IN, donde el saldo sube. La corregí: CASH_IN suma y el resto resta. Una prueba mal diseñada también es un defecto.
2. **El 57% de las operaciones no cierra en el saldo de origen.** 11.336 de 20.000 (56,68%). De ellas, 11.335 son además débitos mayores al saldo (hallazgo 3). La restante es TX008554, una TRANSFER marcada como fraude cuyo saldo no cambió.
3. **Operaciones de débito por un monto mayor al saldo disponible.** 11.335 casos (CASH_OUT 6.314, PAYMENT 3.435, TRANSFER 1.547 y DEBIT 39). En las 10 primeras filas inspeccionadas el saldo nuevo queda en 0 y no son fraude (isFraud = 0). Causa sin explicar, pendiente de investigar.
4. **El fraude es muy poco frecuente:** 37 operaciones de 20.000 (0,19%).
5. **La regla de saldos marcaba diferencias de un centavo por precisión de decimales.** 520 falsos positivos (de 11.856 a 11.336). Corregido (ver BUG-004).