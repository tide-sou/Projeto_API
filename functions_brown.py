

def registar_uma_consulta(agenda, limite_diario):
	import time
	print(r"""
	Deseja marcar consulta para que dia e para que profissional

	Insira para o dia da semana:      Insira o profissional:

	1 - Segunda-feira				  1 - Dra. Ana Silva - Medicina Geral
	2 - Terça-feira					  2 - Dr. Rui Costa - Dermatologia
	3 - Quarta-feira				  3 - Dra. Marta Reis - Pediatria
	4 - Quinta-feira
	5 - Sexta-feira

	""")
	dia = 0
	profissional = 0
	valido = False

	while not valido:
		
			opcao_dia = input("Dia (1-5): ")
			opcao_profissional = input("Profissional (1-3): ")

			if opcao_dia.isdigit() and opcao_profissional.isdigit():
				dia = int(opcao_dia)
				profissional = int(opcao_profissional)
				if 1 <= dia <= 5 and 1<= profissional <= 3:
					valido = True			
				else:
					print("O dia tem de estar entre 1 e 5 e o professional entre 1 e 3.")
					time.sleep(4.0)
			else:
				print("Entrada inválida. O dia tem de ser um numero entre 1 e 5 e o professional um numero entre 1 e 3.")
				time.sleep(4.0)
	
	dia -= 1
	profissional -= 1

	if agenda[profissional][dia] >= limite_diario[profissional]:
		print("Limite de consultas atingido para este profissional\nPor favor tente marcar noutro dia ou com outro profissional")
		time.sleep(4.0)
	else: 
		agenda[profissional][dia] += 1
		print("A sua consulta foi resgistada")
		time.sleep(1.5)

def cancelar_uma_consulta(agenda):
	import time
	print(r"""
	Deseja cancelar uma consulta para que dia e para que profissional
	
	Insira para o dia da semana:      Insira o profissional:
	
	1 - Segunda-feira				  1 - Dra. Ana Silva - Medicina Geral
	2 - Terça-feira					  2 - Dr. Rui Costa - Dermatologia
	3 - Quarta-feira				  3 - Dra. Marta Reis - Pediatria
	4 - Quinta-feira
	5 - Sexta-feira
	
	""")
	dia = 0
	profissional = 0
	valido = False

	#    if opcao.isdigit():
    #    menu = int(opcao)
    #else:
    #    menu = 0
    #    print("Entrada inválida. Por favor, insira um numero entre 1 a 6.")
    #    time.sleep(1.5)
	
	while not valido:
		
			opcao_dia = input("Dia (1-5): ")
			opcao_profissional = input("Profissional (1-3): ")

			if opcao_dia.isdigit() and opcao_profissional.isdigit():
				dia = int(opcao_dia)
				profissional = int(opcao_profissional)
				if 1 <= dia <= 5 and 1<= profissional <= 3:
					valido = True			
				else:
					print("O dia tem de estar entre 1 e 5 e o professional entre 1 e 3.")
					time.sleep(4.0)
			else:
				print("Entrada inválida. O dia tem de ser um numero entre 1 e 5 e o professional um numero entre 1 e 3.")
				time.sleep(4.0)

	dia -= 1
	profissional -= 1
	
	if agenda[profissional][dia] <= 0:
			print("Este profissional não tem consultas este dia que possa cancelar")
			time.sleep(3.0)
	else: 
		agenda[profissional][dia] -= 1
		print("A sua consulta foi cancelada")
		time.sleep(1.5)
