"""
Definición de la clase Mascota para el sistema de gestión de mascotas.
"""


class Mascota:
    """Representa una mascota con sus datos básicos y comportamientos."""

    def __init__(self, nombre: str, especie: str, edad: int) -> None:
        # Atributos de instancia que modelan las características esenciales de la mascota
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self) -> None:
        """Muestra en consola los datos registrados de la mascota."""
        unidad_edad = "año" if self.edad == 1 else "años"
        print(f"Nombre: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} {unidad_edad}")

    def hacer_sonido(self) -> None:
        """Representa de forma abstracta el sonido característico según la especie."""
        especie_normalizada = self.especie.strip().lower()

        # Abstracción del comportamiento según la especie sin exponer detalles complejos
        if especie_normalizada in ("perro", "canino"):
            sonido = "¡Guau, guau!"
        elif especie_normalizada in ("gato", "felino"):
            sonido = "¡Miau!"
        elif especie_normalizada in ("ave", "pájaro", "pajaro", "loro"):
            sonido = "¡Pío, pío!"
        elif especie_normalizada in ("vaca", "bovino"):
            sonido = "¡Muu!"
        else:
            sonido = "Emite un sonido característico."

        print(f"{self.nombre} ({self.especie}) dice: {sonido}")
