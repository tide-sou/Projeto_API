# Menu Principal:
#• Apresentar um menu com opções para consultar agendas, registar uma consulta, cancelar uma consulta, apresentar 
#estatísticas e terminar o programa.
#• O menu deverá repetir-se até o utilizador escolher a opção de terminar.
#• Informar o utilizador quando selecionar uma opção inválida.

import time
from functions_ramos import option4
from functions_brown import cancelar_uma_consulta as cancelar
from functions_brown import marcar_uma_consulta as marcar
from functions_jony import consultar_agendas as consultar
from functions_jony import definir_limite as limite

menu = 0
limite_de_consultas_diarias = [10,10,10] # Cada um destes valores é o limite diario respetivo de cada profissional
profissionais = ['Dra. Ana Silva', 'Dr. Rui Costa', 'Dra. Marta Reis']
especialidades = ['Medicina Geral', 'Dermatologia', 'Pediatria']
dias = ["segunda", "terça", "quarta", "quinta", "sexta"]
consultas = [
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0]  # Nesta matriz as linhas são uma para cada um dos 3 profissionais e em cada linha tas as suas consultas 
]					 # Cada coluna é um dia, 1º coluna é segunda, 2º coluna é terça e por ai adiante

while menu != 6:
    print(r"""
    /===========================\
    |Bem vindo/a à plataforma de|
    |    Gestão de Consultas    |
    \===========================/

    Escolha uma opção:

    1. Consultar agendas
    2. Marcar uma consulta
    3. Cancelar uma consulta
    4. Apresentar estatística
    5. Definir nr máx de consultas/dia/profissional
    6. Fechar o programa
    """)

    opcao = input("O que deseja fazer: ")

    if opcao.isdigit():
        menu = int(opcao)
    else:
        menu = 0
        print("Entrada inválida. Por favor, insira um numero entre 1 a 6.")
        time.sleep(1.5)

    if menu == 1:
        consultar(profissionais, consultas)
    elif menu == 2:
        marcar(consultas, limite_de_consultas_diarias)
    elif menu == 3:
        cancelar(consultas)
    elif menu == 4:
        option4(consultas, profissionais, dias, limite_de_consultas_diarias)
        input("\nPrima Enter para continuar...")
    elif menu == 5:
        limite(profissionais, limite_de_consultas_diarias)
    elif menu == 6:
        print("Programa fechado.")
    else:
        print("Opção inválida.")
        time.sleep(1.5)
            