num1=int(input("Ingresar primer valor:"))
num2=int(input("Ingresar segundo valor:"))
num3=int(input("Ingresar tercer valor:"))
if num1>num2 and num1>num3:
    print("El mayor valor es:",num1)
else:
    if num2>num1 and num2>num3:
        print("El mayor valor es:",num2)
    else:
        print("El mayor valor es:",num3)