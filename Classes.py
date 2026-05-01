from Database.Connection import conectar
import Funcoes
import time

class Tarefa:
    def __init__(self, titulo, status = ''):
        self.titulo = titulo
        self.status = status

    def __str__(self):
        return f'{self.titulo}, {self.status}'
    
class Manipulacao:
        
    def cadastrar_tarefa(self, Cadastro_tarefa):
        titulo = Cadastro_tarefa.titulo
        status = Cadastro_tarefa.status

        conexao, cursor = conectar()

        try:
            cursor.execute(
                f"INSERT INTO tarefas(titulo, status) VALUES ('{titulo}', '{status}')"
            )

            print('Tarefa cadastrada!')

        except:
            cursor.execute(f"""CREATE TABLE tarefas (
                            id INTEGER PRIMARY KEY,
                            titulo TEXT,
                            status TEXT)
                        """)
        conexao.commit()  # Salva as mudanças no BD
        conexao.close() #Fecha o BD

    def listar_tarefas(self, status):
        conexao, cursor = conectar()

        if status == 'Todas':
            cursor.execute(f'SELECT id, titulo, status FROM tarefas')
        else:
            cursor.execute(f"SELECT id, titulo, status FROM tarefas where status = '{status}'")
        
        tarefas = cursor.fetchall()
        
        if tarefas:
            for tarefa in tarefas:
                print(f"ID: {tarefa[0]} | Título: {tarefa[1]} | Status: {tarefa[2]}")
        else:
            print("Nenhuma tarefa encontrada!")
        
        conexao.close()
        return tarefas

    def editar_tarefa(self):
        conexao, cursor = conectar()
        ids = []
        lista_status = ('Pendente', 'Em execucao', 'Concluida', 'Todas')
        status_tarefa = int(input('1 - Pendente\n2 - Em execucao\n3 - Concluida\n4 - Todas\nDigite o status da tarefa: '))
        try:
            if 1 <= status_tarefa <= 3:
                status = lista_status[status_tarefa - 1] #Converte 1,2,3 para índice 0,1,2
                tarefas = self.listar_tarefas(status)
                for tarefa in tarefas:
                    ids.append(tarefa[0])
                    
            elif status_tarefa == 4:
                status = lista_status[status_tarefa - 1] #Converte 1,2,3 para índice 0,1,2
                self.listar_tarefas(status)
                for tarefa in tarefas:
                    ids.append(tarefa[0])
            
            else:
                print('Status invalido! Digite um numero de 1 a 4.')

            usuario = int(input('Digite o id da tarefa para editar: '))

            if usuario not in ids:
                print('Id invalido!')
            else:
                novo_titulo = str(input('Digite o novo titulo: '))
                novo_status = str(input('Digite o novo status: '))

                try:

                    cursor.execute(f"UPDATE tarefas SET titulo = ?, status = ? WHERE id = ?",
                                   (novo_titulo, novo_status, usuario))
                    
                    conexao.commit()
                    conexao.close()

                except ValueError:
                    print('erro')
            
        except ValueError:
            print('Status invalido!')

    def excluir_tarefa(self, id_tarefa):
        
        conexao, cursor = conectar()    
        cursor.execute(f"""SELECT * FROM tarefas Where id = {id_tarefa}""")
        tarefa = cursor.fetchone()

        if tarefa:
            cursor.execute(f"""DELETE FROM tarefas WHERE id = {id_tarefa}""")
            conexao.commit()
            print(f'Tarefa {id_tarefa} deletada!')

        else:
            print('Tarefa não encontrada!')

        conexao.close()
