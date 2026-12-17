# OrderGuard

Herramienta desarrollada en Python para detectar identificadores de pedidos duplicados en archivos CSV.

## Funcionalidades

- Detección de pedidos duplicados.
- Identificación de las filas donde aparecen.
- Validación de encabezados.
- Gestión de archivos inexistentes y vacíos.
- Detección de identificadores vacíos y ausentes.
- Eliminación de espacios innecesarios en los extremos de los identificadores.
- Pruebas automáticas.

## Requisitos

Python 3. No requiere instalar bibliotecas externas.

## Instrucciones de uso

1. Ejecutar `python practica.py`.
2. Ingresar el nombre del archivo CSV.
3. Consultar los resultados en la terminal.

El CSV debe contener una columna llamada `external_order_id`.

El programa no modifica el archivo original.

## Pruebas automáticas

Ejecutar `python test_orderguard.py`.

## Limitaciones

Diseñado para archivos CSV delimitados por comas. La numeración corresponde a registros de datos consecutivos y puede diferir de las líneas físicas en archivos con registros multilínea o líneas en blanco.

## Proyecto

Proyecto educativo de programación aplicada a problemas empresariales, desarrollado como parte de Proyecto 33.