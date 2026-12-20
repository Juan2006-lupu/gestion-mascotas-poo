"""Punto de entrada para probar la clase Mascota."""

from mascota import Mascota


def main() -> None:
    mascota_1 = Mascota("Firulais", "Perro", 3)
    mascota_2 = Mascota("Michi", "Gato", 2)

    print("--- Mascota 1 ---")
    mascota_1.mostrar_informacion()
    mascota_1.hacer_sonido()

    print("\n--- Mascota 2 ---")
    mascota_2.mostrar_informacion()
    mascota_2.hacer_sonido()


if __name__ == "__main__":
    main()
