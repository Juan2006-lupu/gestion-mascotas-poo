"""Sistema básico de gestión de mascotas usando programación tradicional."""


def registrar_mascota() -> dict:
    """Solicita por teclado los datos básicos de una mascota."""
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()
    edad = int(input("Ingrese la edad de la mascota (años): ").strip())
    return {
        "nombre": nombre,
        "especie": especie,
        "edad": edad,
    }


def mostrar_mascota(mascota: dict) -> None:
    """Muestra de forma organizada la información registrada de la mascota."""
    print("\n--- Registro de Mascota (Programación Tradicional) ---")
    print(f"Nombre : {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad   : {mascota['edad']} años")


def main() -> None:
    mascota = registrar_mascota()
    mostrar_mascota(mascota)


if __name__ == "__main__":
    main()
