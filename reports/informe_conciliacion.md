# Informe de conciliación y calidad de datos

## Resumen
- Operaciones en el procesador: 20000
- Operaciones en el libro contable: 19900
- Operaciones del procesador con alguna diferencia: 500
- Porcentaje conciliado: 97.50% (umbral de aprobación: 99%)
- Resultado: **NO APROBADO**

## Diferencias por tipo
| Tipo | Cantidad |
|---|---|
| faltante_en_libro | 200 |
| monto_distinto | 200 |
| duplicado_en_libro | 100 |

## Verificación contra el registro de defectos inyectados
- Defectos inyectados: 500
- Detectados correctamente: 500
- Falsas alarmas: 0

## Calidad de los datos del procesador
| Control | Casos | % del total |
|---|---|---|
| Nulos en columnas clave | 0 | 0.00% |
| Identificadores duplicados | 0 | 0.00% |
| Montos menores o iguales a cero | 0 | 0.00% |
| Tipos de operación inválidos | 0 | 0.00% |
| Saldo de origen incoherente | 11336 | 56.68% |
| Débito mayor al saldo disponible | 11335 | 56.67% |
