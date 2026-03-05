class Persona:
    def __init__(self, nombre):
        self.nombre = nombre


def ejemplo_memoria():
    a = 10
    b = a

    persona1 = Persona("Carlos")
    persona2 = persona1

    print("a:", a)
    print("b:", b)

    print("persona1 id:", id(persona1))
    print("persona2 id:", id(persona2))

    persona2.nombre = "Pedro"

    print("persona1 nombre:", persona1.nombre)
    print("persona2 nombre:", persona2.nombre)


ejemplo_memoria()