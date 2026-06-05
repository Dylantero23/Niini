mayores = 0
menores = 0

for i in range(10):
    nota = int(input("Ingrese la nota: "))

    if nota >= 7:
        mayores += 1
    else:
        menores += 1

print("Cantidad de alumnos con nota mayor o igual a 7:", mayores)
print("Cantidad de alumnos con nota menor a 7:", menores)