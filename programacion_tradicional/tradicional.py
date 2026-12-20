"""
Sistema básico de gestión de mascotas - Enfoque de Programación Tradicional.
No utiliza clases ni objetos; organiza la lógica mediante funciones y diccionarios.
"""


def registrar_mascota() -> dict:
    """Solicita por teclado los datos de una mascota y devuelve un diccionario."""
    print("\n--- Registro de Mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    # Validación básica para asegurar que la edad sea un numero entero no negativo
    while True:
        edad_texto = input("Ingrese la edad de la mascota (en años): ").strip()
        try:
            edad = int(edad_texto)
            if edad < 0:
                print("La edad no puede ser negativa. Intente de nuevo.")
                continue
            break
        except ValueError:
            print("Entrada invalida. Por favor, ingrese un número entero.")

    return {
        "nombre": nombre,
        "especie": especie,
        "edad": edad,
    }


def mostrar_mascotas(mascotas: list[dict]) -> None:
    """Muestra de forma organizada la informacion de las mascotas registradas."""
    print("\n=== Listado de Mascotas Registradas ===")
    if not mascotas:
        print("No hay mascotas registradas.")
        return

    for indice, mascota in enumerate(mascotas, start=1):
        print(f"\nMascota #{indice}")
        print(f"  Nombre : {mascota['nombre']}")
        print(f"  Especie: {mascota['especie']}")
        print(f"  Edad   : {mascota['edad']} {'año' if mascota['edad'] == 1 else 'años'}")


def main() -> None:
    """Funcion principal que coordina el registro y la visualizacion."""
    mascotas_registradas: list[dict] = []

    while True:
        mascota = registrar_mascota()
        mascotas_registradas.append(mascota)

        continuar = input("\n¿Desea registrar otra mascota? (s/n): ").strip().lower()
        if continuar != "s":
            break

    mostrar_mascotas(mascotas_registradas)


if __name__ == "__main__":
    main()
