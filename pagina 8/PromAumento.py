sueldo = float(input("Ingrese el sueldo del operario: "))
antiguedad = int(input("Ingrese los años de antigüedad: "))

if sueldo < 500 and antiguedad >= 10:
    aumento = sueldo * 0.20
    sueldo_final = sueldo + aumento
    print("Sueldo con aumento del 20%:", sueldo_final)

elif sueldo < 500 and antiguedad < 10:
    aumento = sueldo * 0.05
    sueldo_final = sueldo + aumento
    print("Sueldo con aumento del 5%:", sueldo_final)

else:
    print("Sueldo sin cambios:", sueldo)