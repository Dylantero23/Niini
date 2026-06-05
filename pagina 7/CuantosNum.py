num=int(input("Inserta un número entre 1 y 999: "))
if num>=10:
    if num>=100:
        if num>999:
            print("Error, revise el número indicado")
        else:
            print("El número es de 3 cifras")
    else:
        print("El número es de 2 cifras")
else:
    print("El número es de 1 cifra")
print("Fin del ejericicio")