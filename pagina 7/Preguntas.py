total_preguntas=int(input('Cuantas preguntas fueron?:  '))
total_correctas=int(input('Cuantas preguntas fueron correctas?:  '))

porcentaje=total_correctas*100/total_preguntas

if porcentaje>=90:
	print('Nivel maximo')
else:
	if porcentaje >=75 and porcentaje<90:
		print('Nivel medio')

	elif porcentaje >=50 and porcentaje<75:
		print('Nivel regular')
	else:
		print('Fuera de nivel')