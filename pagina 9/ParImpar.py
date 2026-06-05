n = int(input("Ingrese la cantidad de números: "))

pares = 0
impares = 0

for i in range(n):
    numero = int(input("Ingrese un número: "))

    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

print("Cantidad de números pares:", pares)
print("Cantidad de números impares:", impares)