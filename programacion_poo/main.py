"""
Punto de entrada para probar la clase Mascota mediante la creación de objetos.
"""

from mascota import Mascota


def main() -> None:
    """Crea instancias de Mascota y ejecuta sus métodos."""
    # Creación de objetos (instancias) de la clase Mascota
    mascota_1 = Mascota(nombre="Max", especie="Perro", edad=3)
    mascota_2 = Mascota(nombre="Luna", especie="Gato", edad=2)
    mascota_3 = Mascota(nombre="Kiki", especie="Loro", edad=1)

    mascotas = [mascota_1, mascota_2, mascota_3]

    print("=== Información y Sonidos de las Mascotas (POO) ===\n")
    for mascota in mascotas:
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
        print("-" * 50)


if __name__ == "__main__":
    main()
