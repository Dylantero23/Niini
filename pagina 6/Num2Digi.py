num = input("Ingrese un número del 1 al 99: ") 
numnum = int(num) 
numtexto = str(num) 
if numnum >=0 and numnum <=99: 
    cntnum = len(numtexto) 
    if cntnum == 2: print("Es un número de dos dígitos") 
    elif cntnum == 1: print("El número es de un dígito") 
    else: 
        print("El número no es válido")