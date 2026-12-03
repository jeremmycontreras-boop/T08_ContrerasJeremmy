
# Test 08 – Diagnóstico de fuga de información

## Información general

- **Estudiante:** Jeremmy Contreras
- **Universidad:** Universidad de Santiago de Chile (USACH)
- **Carrera:** Ingeniería Civil en Obras Civiles
- **Asignatura:** Herramientas Computacionales para Ingeniería II
- **Unidad 4:** Herramientas de inteligencia artificial
- **Fecha:** 3 de diciembre de 2026

## 1. Objetivo

El objetivo de este trabajo es diagnosticar y corregir los problemas de fuga de información presentes en un procedimiento de aprendizaje automático aplicado a vigas sometidas a diferentes casos de carga.

Se busca garantizar una separación adecuada de los datos de entrenamiento y prueba, permitiendo evaluar la capacidad de generalización frente a estructuras no conocidas previamente.

## 2. Descripción de los datos

El conjunto de datos contiene 12 vigas con cinco casos de carga por estructura, obteniendo un total de 60 registros.

Las variables consideradas son:

| Variable | Descripción | Unidad |
|---|---|---|
| beam_id | Identificador de la viga | - |
| case_id | Identificador del caso de carga | - |
| L_m | Longitud de la viga | m |
| b_m | Ancho de la sección | m |
| h_m | Altura de la sección | m |
| E_Pa | Módulo de elasticidad | Pa |
| P_N | Carga aplicada | N |
| delta_mm | Flecha de referencia | mm |

Los datos proporcionados son sintéticos y no corresponden a ensayos experimentales ni a simulaciones realizadas en ANSYS MAPDL.

## 3. Diagnóstico del procedimiento original

Se identificaron los siguientes problemas:

- División aleatoria por filas, permitiendo que casos de carga de una misma viga aparezcan en entrenamiento y prueba.
- Ajuste del escalador utilizando la totalidad de los datos antes de realizar la separación.
- Ausencia de una partición de validación independiente para una eventual selección de modelos.
- Ausencia de una referencia física que permita interpretar los errores obtenidos.

Estos problemas pueden generar evaluaciones poco representativas de la capacidad de generalización frente a nuevas estructuras.

## 4. Corrección implementada

El código corregido realiza las siguientes operaciones:

1. Importa y verifica los datos originales.
2. Identifica el solapamiento de vigas del procedimiento defectuoso.
3. Separa los datos mediante GroupShuffleSplit, utilizando beam_id como identificador de grupo.
4. Ajusta StandardScaler exclusivamente con los datos de entrenamiento.
5. Transforma los datos de prueba utilizando el escalador previamente ajustado.
6. Comprueba automáticamente que no existan vigas compartidas entre entrenamiento y prueba.
7. Calcula una referencia analítica basada en la teoría de Euler-Bernoulli.
8. Exporta los resultados y las particiones obtenidas.

Se utiliza una semilla aleatoria igual a 7 para garantizar la reproducibilidad del procedimiento.

## 5. Resultados obtenidos

| Indicador | Resultado |
|---|---:|
| Total de vigas | 12 |
| Total de casos de carga | 60 |
| Vigas de entrenamiento | 9 |
| Casos de entrenamiento | 45 |
| Vigas de prueba | 3 |
| Casos de prueba | 15 |
| Vigas compartidas en el procedimiento original | 8 |
| Vigas compartidas en el procedimiento corregido | 0 |
| MAE de la referencia analítica | 0,022583 mm |
| Error absoluto máximo | 0,037279 mm |

Las comprobaciones automáticas verifican que los grupos son mutuamente excluyentes y que el escalador fue ajustado únicamente con los datos de entrenamiento.

## 6. Referencia física

Se utiliza como baseline la expresión analítica de la flecha máxima de una viga en voladizo sometida a una carga puntual en su extremo libre:

$$
\delta = \frac{PL^3}{3EI}
$$

Para una sección transversal rectangular:

$$
I = \frac{bh^3}{12}
$$

Las hipótesis consideradas son:

- Material homogéneo y linealmente elástico.
- Viga prismática de sección rectangular constante.
- Empotramiento perfecto en uno de sus extremos.
- Carga puntual transversal en el extremo libre.
- Pequeñas deformaciones.
- Deformaciones por cortante despreciadas.

El resultado se obtiene inicialmente en metros y posteriormente se convierte a milímetros para compararlo con los datos proporcionados.

Esta referencia es independiente de las etiquetas del conjunto de datos y no requiere entrenamiento.

## 7. Estructura del repositorio

| Archivo | Descripción |
|---|---|
| README.md | Documentación general del trabajo |
| pipeline_corregido.py | Procedimiento corregido y comprobaciones automáticas |
| pipeline_para_auditar.py | Código defectuoso proporcionado por el profesor |
| datos_vigas_test08.csv | Conjunto de datos original |
| particiones.csv | Distribución de los casos de carga |
| baseline_test.csv | Resultados de la referencia analítica |
| salida_control.txt | Resultados de la ejecución y verificaciones |
| requirements.txt | Dependencias y versiones utilizadas |
| informe.tex | Código fuente del informe LaTeX |
| bibfile.bib | Referencias bibliográficas |
| informe.pdf | Informe técnico final |

## 8. Ejecución del programa

El procedimiento fue ejecutado utilizando las siguientes versiones:

- Python 3.13.5
- NumPy 2.3.5
- Pandas 2.2.3
- Scikit-learn 1.8.0

Para instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

Para ejecutar el programa:

```bash
python pipeline_corregido.py
```

La ejecución genera automáticamente los archivos particiones.csv y baseline_test.csv, además de mostrar en la terminal los resultados de las comprobaciones.

No se debe utilizar la opción python -O, debido a que desactiva las aserciones empleadas en las verificaciones.

## 9. Validación y generalización

Una partición adicional de validación permitiría seleccionar modelos e hiperparámetros sin utilizar los datos de prueba.

Esta partición también debería realizarse mediante grupos mutuamente excluyentes por beam_id, reservando el conjunto de prueba exclusivamente para la evaluación final.

Debido a la cantidad limitada de estructuras disponibles, los resultados deben interpretarse considerando el tamaño de la muestra.

En este trabajo no se entrena una red neuronal, ya que el objetivo principal corresponde al diagnóstico y corrección del procedimiento.

## 10. Conclusión

La separación por identificador de viga permite eliminar el solapamiento de estructuras entre los conjuntos de entrenamiento y prueba.

Asimismo, el ajuste del escalador exclusivamente con los datos de entrenamiento evita la incorporación de información del conjunto de prueba durante el preprocesamiento.

La incorporación de una referencia analítica permite interpretar los resultados desde el punto de vista de la mecánica estructural, complementando las comprobaciones computacionales.

## 11. Declaración de uso de inteligencia artificial

Se utilizó ChatGPT como herramienta de asistencia para el diagnóstico del procedimiento original, la elaboración del código corregido, la documentación y la redacción del informe técnico.

Los resultados numéricos fueron obtenidos mediante la ejecución del código Python y sus comprobaciones automáticas, no mediante respuestas generadas por inteligencia artificial.

## 12. Referencias

- [Scikit-learn – Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html)
- [Scikit-learn – GroupShuffleSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupShuffleSplit.html)
- [PyTorch – Learn the Basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html)
- Material docente de la Unidad 4, Herramientas Computacionales para Ingeniería II, Universidad de Santiago de Chile.
