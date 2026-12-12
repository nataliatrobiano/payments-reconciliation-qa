# Payments Reconciliation QA

[![Pruebas](https://github.com/nataliatrobiano/payments-reconciliation-qa/actions/workflows/tests.yml/badge.svg)](https://github.com/nataliatrobiano/payments-reconciliation-qa/actions/workflows/tests.yml)

Conciliación y control de calidad automático de transacciones de pagos, con Python, pandas, pytest y GitHub Actions.

**English summary:** Python project that reconciles a payment processor against a ledger, detects missing, duplicated and mismatched transactions, and runs data quality checks. Tests (pytest) run automatically on every push with GitHub Actions. Data: a 20,000-row sample of a Kaggle dataset described as synthetic (PAYSIM), plus a second system generated with known defects.

## Qué hace
- Compara las operaciones de un procesador de pagos contra un libro contable y detecta las faltantes, las duplicadas y las que tienen el monto distinto.
- Aplica 6 reglas de calidad de datos: nulos en columnas clave, identificadores duplicados, montos no positivos, tipos de operación inválidos, saldo de origen incoherente y débito mayor al saldo.
- Verifica su propio trabajo: el libro contable se genera con 500 defectos conocidos y una prueba comprueba que se detectan todos, sin falsas alarmas.
- Genera un informe automático con el porcentaje conciliado y un resultado de aprobación.
- Corre solo en GitHub Actions en cada cambio.

## Resultados
- Operaciones del procesador: 20.000. Operaciones del libro contable: 19.900.
- Defectos inyectados: 500 (200 faltantes, 200 montos distintos y 100 duplicados). Detectados: 500. Falsas alarmas: 0.
- Porcentaje conciliado: 97.50%, por debajo del umbral de 99%. El resultado es NO APROBADO, que es lo esperado porque se inyectaron defectos.
- En los datos originales de PaySim: 11.335 débitos con monto mayor al saldo disponible (56,67%) y 11.336 saldos de origen incoherentes (56,68%). Ver los informes de error.
- 18 pruebas automáticas.

## Cómo ejecutarlo
1. Instalar las dependencias: `pip install -r requirements.txt`
2. Correr las pruebas: `pytest`
3. Generar el informe: `python -m src.report`. Crea `reports/informe_conciliacion.md` y `reports/diferencias.csv`.

## Estructura del repositorio
- `src/`: generación de datos, reglas de calidad, conciliación e informe
- `tests/`: pruebas automáticas (pytest)
- `data/sample/`: muestra de PaySim, libro contable generado y registro de defectos
- `reports/`: informe de conciliación y evidencias
- `docs/bug-reports/`: informes de error
- `.github/workflows/`: ejecución automática en GitHub Actions

## Datos y créditos
- Dataset: «PAYSIM», publicado en Kaggle por Nayan Preetham (https://www.kaggle.com/datasets/moonknightmarvel/paysim), con licencia [Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) 
- Procedencia: la descripción dice que es un conjunto sintético generado con el simulador PaySim, pero la sección Provenance de la misma página dice que el autor lo obtuvo de una empresa con la que trabajó, sin dar más detalles. Por eso este proyecto no afirma nada sobre el origen real de los datos y los usa solo con fines de demostración.
- Cambios realizados: se usó una muestra aleatoria de 20.000 filas (semilla fija 42) y se agregó un identificador de transacción.
- El libro contable es sintético: lo genera `src/make_ledger.py` con defectos conocidos, registrados en `data/sample/defect_log.csv`.

## Informes de error
- [BUG-001](docs/bug-reports/BUG-001.md): débitos con monto mayor al saldo disponible
- [BUG-002](docs/bug-reports/BUG-002.md): saldo de origen incoherente
- [BUG-003](docs/bug-reports/BUG-003.md): falso positivo de CASH_IN en la primera versión de la regla (corregido)
- [BUG-004](docs/bug-reports/BUG-004.md): diferencias de un centavo por precisión de decimales (corregido)

## Limitaciones
- El dataset se describe como sintético, pero su procedencia no está clara (ver «Datos y créditos»). Los hallazgos describen estos datos y no se pueden extrapolar a un sistema real.
- La causa de los saldos incoherentes en PaySim no está determinada.
- La conciliación compara por identificador y monto, con una tolerancia de un centavo.

## Próximos pasos
- Una consulta SQL que reproduzca la conciliación.
- Un tablero en Power BI con los resultados.
