print("escribi las 3 notas para saber si estas aprobado")
nota1 = float(input("escribe la 1era nota: "))
nota2 = float(input("escribe la 2da nota: "))
nota3 = float(input("escribe la 3ra nota: "))

promedio = (nota1+nota2+nota3)/3

if promedio>=7:
    print(f"estas aprobado, nota final: {promedio: .2f}")

else:
    print(f"estas desaprobado, nota final:{promedio: .2f}")