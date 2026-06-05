n = int(input("Ingrese la cantidad de personas: "))

suma = 0

for i in range(n):
    altura = float(input("Ingrese la altura: "))
    suma += altura

promedio = suma / n

print("La altura promedio es:", promedio)