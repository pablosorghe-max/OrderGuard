import practica
from tempfile import TemporaryDirectory
from pathlib import Path

with TemporaryDirectory() as carpeta:

    archivo = Path(carpeta) / "prueba.csv"

    # Prueba 1: pedidos duplicados
    archivo.write_text(
        "external_order_id,producto\n"
        "ORD-001,Zapatillas\n"
        "ORD-002,Remera\n"
        "ORD-001,Zapatillas\n"
    )

    assert practica.analizar_archivo(archivo) == {
        "ORD-001": [2, 4],
        "ORD-002": [3]
    }

    print("Prueba 1: correcta")

    # Prueba 2: pedidos sin duplicados
    archivo.write_text(
        "external_order_id,producto\n"
        "ORD-001,Zapatillas\n"
        "ORD-002,Remera\n"
    )

    assert practica.analizar_archivo(archivo) == {
        "ORD-001": [2],
        "ORD-002": [3]
    }

    print("Prueba 2: correcta")

    # Prueba 3: identificadores vacíos
    archivo.write_text(
        "external_order_id,producto\n"
        ",Remera\n"
        "ORD-001,Zapatillas\n"
    )

    assert practica.analizar_archivo(archivo) == {
        "ORD-001": [3]
    }

    print("Prueba 3: correcta")

    # Prueba 4: identificadores con espacios
    archivo.write_text(
        "external_order_id,producto\n"
        "ORD-001,Zapatillas\n"
        " ORD-001 ,Remera\n"
    )

    assert practica.analizar_archivo(archivo) == {
        "ORD-001": [2, 3]
    }

    print("Prueba 4: correcta")

print("Todas las pruebas fueron superadas")