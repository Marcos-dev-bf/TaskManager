from Classes import *
import time

def leia_int(mensagem):
    while True:
        try:
            Usuario = int(input(mensagem))
            return Usuario
        
        except ValueError:
            print('Digite um numero inteiro')
        

def opcoes(lista):
    for c, linha in enumerate(lista):
        print(f'{c+1} - {linha}')
    
    Usuario = leia_int('Digite a opção: ')
    return Usuario

def cadastrar_tarefa(manipular):
    lista_status = ('Pendente', 'Em execucao', 'Concluida', 'Todas')
    continuar = True
    while continuar == True:
        titulo_tarefa = str(input('Digite o nome da tarefa: '))
        status_tarefa = leia_int('1 - Pendente\n2 - Em execucao\n3 - Concluida\nDigite o status da tarefa: ')
        print('-'*20)

        try:
            if 1 <= status_tarefa <=3:
                status_tarefa = lista_status[status_tarefa - 1] #Converte 1,2,3 para índice 0,1,2
                tarefa = Tarefa(titulo_tarefa, status_tarefa)
                manipular.cadastrar_tarefa(tarefa)
            else:
                print('Status invalido! Digite um numero de 1 a 3.')
                    
        except ValueError:
            print('Status invalido!')

        print('-'*20)
        usuario = int(input('Mais alguma tarefa a ser cadastrada?\nSim = 1\nNão = 2\nDigite o numero da opção: '))

        if usuario == 1:
            continuar = True

        if usuario == 2:
            continuar = False
            
def listar_status(manipular):
    ids = []
    lista_status = ('Pendente', 'Em execucao', 'Concluida', 'Todas')
    status_tarefa = leia_int('1 - Pendente\n2 - Em execucao\n3 - Concluida\n4 - Todas\nDigite o status da tarefa: ')
    try:
        if 1 <= status_tarefa <= 3:
            status = lista_status[status_tarefa - 1] #Converte 1,2,3 para índice 0,1,2
            tarefas = manipular.listar_tarefas(status)
            for tarefa in tarefas:
                ids.append(tarefa[0])
            return ids

        elif status_tarefa == 4:
            status = lista_status[status_tarefa - 1] #Converte 1,2,3 para índice 0,1,2
            manipular.listar_tarefas(status)
            for tarefa in tarefas:
                ids.append(tarefa[0])
            return ids

        else:
            print('Status invalido! Digite um numero de 1 a 4.')
                    
    except ValueError:
        print('Status invalido!')
    
def excluir_tarefa(manipular):

    ids = listar_status(manipular)
    print('-'*20)
    usuario = leia_int('Digite o ID da tarefa para ser exlcuida: ')
    if usuario not in ids:
        print('O id selecionado nao é de acordo com o status selecionado')
    else:
        manipular.excluir_tarefa(usuario)

def menu():
    from Classes import Manipulacao
    manipular = Manipulacao()#todas são chamadas passando manipular de dentro da função
    lista_opcoes = ('cadastrar_tarefa', 'listar_tarefas', 'editar_tarefa', 'excluir_tarefa', 'Fechar o programa')
    lista_status = ('Pendente', 'Em execucao', 'Concluida', 'Todas')
    opcao = opcoes(lista_opcoes)
    print('-'*20)

    if opcao == 1: #Cadastra tarefas
        cadastrar_tarefa(manipular)

    elif opcao ==2:
        listar_status(manipular)

    elif opcao == 3:   #edita as tarefas...
        manipular.editar_tarefa()

    elif opcao == 4: #Exclui tarefas apartir dos ids
        excluir_tarefa(manipular)
        
    elif opcao == 5: #Fecha o codigo
        print('Saindo do programa...')
        time.sleep(1)
    
    else:
        print('Digite uma opção valida!')
        


        

#Criar menu interativo
#Validar entradas do usuário