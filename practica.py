import csv

print(__name__)


def analizar_archivo(nombre_archivo):
    vistos = {}

    try:
        with open(nombre_archivo, "r") as archivo:
            lector = csv.DictReader(archivo)

            if lector.fieldnames is None:
                print("Error: el archivo está vacío")
                raise SystemExit(1)

            if "external_order_id" not in lector.fieldnames:
                print("Error: falta la columna external_order_id")
                raise SystemExit(1)

            for numero, fila in enumerate(lector, start=2):
                identificador = fila["external_order_id"]

                if identificador is None:
                    print("Identificador ausente en la fila", numero)
                    continue

                identificador = identificador.strip()

                if identificador == "":
                    print("Identificador vacío en la fila", numero)
                    continue

                if identificador in vistos:
                    vistos[identificador].append(numero)
                else:
                    vistos[identificador] = [numero]

    except FileNotFoundError:
        print("El archivo no fue encontrado.")
        raise SystemExit(1)

    return vistos


def mostrar_duplicados(vistos):
    hay_duplicados = False

    for identificador in vistos:
        if len(vistos[identificador]) > 1:
            hay_duplicados = True
            print(identificador, vistos[identificador])

    if not hay_duplicados:
        print("No se encontraron duplicados")


if __name__ == "__main__":
    nombre_archivo = input("Ingresá el nombre del archivo: ")
    vistos = analizar_archivo(nombre_archivo)
    mostrar_duplicados(vistos)