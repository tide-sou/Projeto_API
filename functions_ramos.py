def consulta_sum(list):
	sum = 0
	for i in list:
		sum += i
	return(sum)

def total_consulta_sum(matrix):
	sum = 0
	for i in range(len(matrix)):
		sum += consulta_sum(matrix[i])
	return(sum)

def consultas_max_profissional(matrix, profissionais):
	best_i = 0
	best_total = consulta_sum(matrix[0])
	for i in range(1, len(matrix)):
		total = consulta_sum(matrix[i])
		if total > best_total:
			best_total = total
			best_i = i
	return(profissionais[best_i])

def consultas_max_semana(matrix, semana):
	best_j = 0
	best_total = 0
	for i in range(len(matrix)):
		best_total += matrix[i][0]
	for j in range(1, len(matrix[0])):
		total = 0
		for i in range(len(matrix)):
			total += matrix[i][j]
		if total > best_total:
			best_total = total
			best_j = j
	return(semana[best_j])

def avg_profissional(lst):
	return(consulta_sum(lst) / len(lst))

def limite_consultas(matrix, profissionais, limit):
	wasWarned = False
	for i in range(len(matrix)):
		warned = False
		for j in matrix[i]:
			if j + 2 >= limit[i] and not(warned):
				wasWarned = True
				warned = True
				print(f"O profissional {profissionais[i]} já está perto do limite de consultas")
	if not(wasWarned):
		print("Nenhum aviso.")



def option4(matrix, profissionais, semana, limite_de_consultas_diarias):
	print(rf"""
	/========================\
	|Estatistica de marcações|
	\========================/

	Número total de consultas esta semana:
	|{total_consulta_sum(matrix)}|
	Profissional com mais consultas esta semana:
	|{consultas_max_profissional(matrix, profissionais)}|
	Dia da semana com mais consultas:
	|{consultas_max_semana(matrix, semana)}|
	A média diária de consultas d@ {profissionais[0]} é:
	|{avg_profissional(matrix[0])}|
	A média diária de consultas d@ {profissionais[1]} é:
	|{avg_profissional(matrix[1])}|
	A média diária de consultas d@ {profissionais[2]} é:
	|{avg_profissional(matrix[2])}|
	==================================
	AVISOS:""")
	limite_consultas(matrix, profissionais, limite_de_consultas_diarias)