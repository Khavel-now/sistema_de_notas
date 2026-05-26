# sistema de gestion de notitas v5.2.0.1
print("\n\n\n---------------------------------------------------------")
print("-------------- SISTEMA DE GESTION DE NOTAS --------------")
print("---------------------------------------------------------")

notas = []

# como extra, pedir la cantidad de notas (con opción de cancelar para evitar el bug cuando la cantidad sea 0)
while True:
    entrada = input("\nCuantas notas deseas ingresar? (o escribe 'n' para cancelar)\n\n")
    
    if entrada == 'n':
        print("\nOperacion cancelada por su majestad\n")
        exit()
    
    try: #concepto adquiridos de foros en reddit
        n = int(entrada)
        if n < 0:
            print("\nError: no se puede ingresar un numero negativo")
            continue
        if n == 0:
            print("\nDebes ingresar al menos una nota")
            continue
        break
    except ValueError: #por si algun valor no es adecuado
        print("\nError: ingrese un numero entero valido o 'n' para cancelar")

# un print extra unicamente por estetica
print("")

# ingreso de notas (ahora si con validacion)
for i in range(1, n + 1):
    while True:
        nota = float(input(f"Ingresa la nota {i}: "))
        if 0 <= nota <= 20:
            notas.append(nota)
            break
        else:
            print("Nota invalida, solo se aceptan notas que esten entre 0 y 20")

# funcion principal (calcular max, min y promedio)
def calcular_notas(notas):
    suma = 0
    max_nota = notas[0]
    min_nota = notas[0]
    
    for nota in notas:
        suma += nota
        if nota > max_nota:
            max_nota = nota
        if nota < min_nota:
            min_nota = nota
    
    promedio = suma / len(notas)
    return promedio, max_nota, min_nota


# funcion poor vlor (contar a los aprobados)
def contar_aprobados(notas):
    contador = 0
    for nota in notas:
        if nota >= 12:
            contador += 1
    return contador


# ejecutando las funciones
promedio, nota_max, nota_min = calcular_notas(notas)
aprobados = contar_aprobados(notas)
total = len(notas)
desaprobados = total - aprobados

porc_aprobados = (aprobados / total) * 100
porc_desaprobados = (desaprobados / total) * 100

# reporte final
print("\n\n--- Reporte del salon ---\n")
print(f"Notas ingresadas: {notas}")
print(f"Promedio     : {promedio:.2f}")
print(f"Nota máxima  : {nota_max}")
print(f"Nota mínima  : {nota_min}")
print()
print(f"Aprobados    : {aprobados} ({porc_aprobados:.2f}%)")
print(f"Desaprobados : {desaprobados} ({porc_desaprobados:.2f}%)\n")

# alerta si casi todo el salon ya fue ya (mas del 75% desaprobado)
if porc_desaprobados > 75:
    print("\nALERTA! mas del 75% de todo el salon ha desaprobado!!")

print("\nReporte generado exitosamente!!\n")