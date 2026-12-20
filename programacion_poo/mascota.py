"""Modelo orientado a objetos para representar una mascota."""


class Mascota:
    """Clase que encapsula los datos y comportamientos básicos de una mascota."""

    def __init__(self, nombre: str, especie: str, edad: int) -> None:
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self) -> None:
        """Imprime los atributos principales de la mascota."""
        print(f"Mascota: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años")

    def hacer_sonido(self) -> str:
        """Retorna un sonido representativo según la especie."""
        especie_normalizada = self.especie.strip().lower()
        if especie_normalizada in ("perro", "canino"):
            sonido = "¡Guau, guau!"
        elif especie_normalizada in ("gato", "felino"):
            sonido = "¡Miau!"
        else:
            sonido = "¡Sonido característico!"
        print(f"{self.nombre} dice: {sonido}")
        return sonido
