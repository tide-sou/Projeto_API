# Função 1.

def consultar_agendas(profissionais, consultas):
    print("   Consultar agendas ")
    print("1-" + profissionais[0])
    print("2-" + profissionais[1])
    print("3-" + profissionais[2])

    escolha = 0
    while escolha != 1 and escolha != 2 and escolha != 3:
        escolha = int(input("Introduz um número de 1 a 3: "))
        if escolha != 1 and escolha != 2 and escolha != 3:
            print("Escolha inválida!")
    p = escolha - 1
    print("Agenda de ", profissionais[p])
    print("Segunda: ", consultas[p][0])
    print("Terça:   ", consultas[p][1])
    print("Quarta:  ", consultas[p][2])
    print("Quinta:  ", consultas[p][3])
    print("Sexta:   ", consultas[p][4])
# Função 5.
def definir_limite(profissionais, limites):
    print("   Definir limite diário ")
    print("1-" + profissionais[0])
    print("2-" + profissionais[1])
    print("3-" + profissionais[2])

    escolha = 0
    while escolha != 1 and escolha != 2 and escolha != 3:
        escolha = int(input("Introduz um número de 1 a 3: "))
        if escolha != 1 and escolha != 2 and escolha != 3:
            print("Escolha inválida!")
    p = escolha - 1

    print("Limite atual de ", profissionais[p], ": ", limites[p])
    limites[p] = int(input("Introduz o novo limite diário: "))
    print("Limite de ", profissionais[p], " alterado para ", limites[p])
   