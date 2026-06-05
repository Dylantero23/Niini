n = int(input("Ingrese la cantidad de empleados: "))

entre_100_300 = 0
mayor_300 = 0
gasto_total = 0

for i in range(n):
    sueldo = float(input("Ingrese el sueldo: "))

    if sueldo >= 100 and sueldo <= 300:
        entre_100_300 += 1
    elif sueldo > 300:
        mayor_300 += 1

    gasto_total += sueldo

print("Empleados que cobran entre $100 y $300:", entre_100_300)
print("Empleados que cobran más de $300:", mayor_300)
print("Gasto total en sueldos:", gasto_total)