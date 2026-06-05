# Turno mañana
suma_manana = 0

for i in range(5):
    edad = int(input("Ingrese la edad del estudiante del turno mañana: "))
    suma_manana += edad

promedio_manana = suma_manana / 5

# Turno tarde
suma_tarde = 0

for i in range(6):
    edad = int(input("Ingrese la edad del estudiante del turno tarde: "))
    suma_tarde += edad

promedio_tarde = suma_tarde / 6

# Turno noche
suma_noche = 0

for i in range(11):
    edad = int(input("Ingrese la edad del estudiante del turno noche: "))
    suma_noche += edad

promedio_noche = suma_noche / 11

print("Promedio turno mañana:", promedio_manana)
print("Promedio turno tarde:", promedio_tarde)
print("Promedio turno noche:", promedio_noche)

if promedio_manana > promedio_tarde and promedio_manana > promedio_noche:
    print("El turno mañana tiene el promedio mayor")

elif promedio_tarde > promedio_noche:
    print("El turno tarde tiene el promedio mayor")

else:
    print("El turno noche tiene el promedio mayor")