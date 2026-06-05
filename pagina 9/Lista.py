suma_lista1 = 0
suma_lista2 = 0

print("Carga de la lista 1")
for i in range(15):
    valor = int(input("Ingrese un valor: "))
    suma_lista1 += valor

print("Carga de la lista 2")
for i in range(15):
    valor = int(input("Ingrese un valor: "))
    suma_lista2 += valor

if suma_lista1 > suma_lista2:
    print("Lista 1 mayor")
elif suma_lista2 > suma_lista1:
    print("Lista 2 mayor")
else:
    print("Listas iguales")