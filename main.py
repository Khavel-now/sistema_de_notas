# sistema de gestion de notitas v1
print("---------------------------------------------------------")
print("-------------- SISTEMA DE GESTION DE NOTAS --------------")
print("---------------------------------------------------------")

# coomo primer paso, pedir la cantidad de notas
n = int(input("\n¿Cuántas notas deseas ingresar? "))

notas = []

# ingreso de notas (ahora si con validacion)
for i in range(1, n + 1):
    while True:
        nota = float(input(f"Ingresa la nota {i}: "))
        if 0 <= nota <= 20:
            notas.append(nota)
            break
        else:
            print("Nota invalida, solo se aceptan notas que esten entre 0 y 20")

print("\nNotas ingresadas:", notas)