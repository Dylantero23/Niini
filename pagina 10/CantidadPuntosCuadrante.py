n = int(input("Ingrese la cantidad de puntos: "))

primer = 0
segundo = 0
tercero = 0
cuarto = 0

for i in range(n):
    x = int(input("Ingrese x: "))
    y = int(input("Ingrese y: "))

    if x > 0 and y > 0:
        primer += 1
    elif x < 0 and y > 0:
        segundo += 1
    elif x < 0 and y < 0:
        tercero += 1
    elif x > 0 and y < 0:
        cuarto += 1

print("Puntos en el primer cuadrante:", primer)
print("Puntos en el segundo cuadrante:", segundo)
print("Puntos en el tercer cuadrante:", tercero)
print("Puntos en el cuarto cuadrante:", cuarto)