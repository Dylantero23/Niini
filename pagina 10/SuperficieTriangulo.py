n = int(input("Ingrese la cantidad de triángulos: "))

mayores_12 = 0

for i in range(n):
    base = float(input("Ingrese la base: "))
    altura = float(input("Ingrese la altura: "))

    superficie = (base * altura) / 2

    print("Base:", base)
    print("Altura:", altura)
    print("Superficie:", superficie)

    if superficie > 12:
        mayores_12 += 1

print("Cantidad de triángulos con superficie mayor a 12:", mayores_12)