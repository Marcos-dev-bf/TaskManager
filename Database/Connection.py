import sqlite3


#conexão com banco
def conectar():
    conexao = sqlite3.connect("banco.db") #Se existe não existe BD ele cria automaticamente
    cursor = conexao.cursor() #Cursor é como "a mão" que envia comandos para o banco.
    return conexao, cursor

#Criando uma tabela
#cursor.execute("""
#CREATE TABLE tarefas (
#    id INTEGER PRIMARY KEY,
#    titulo TEXT,
#    status TEXT)
#""") #INTEGER → número \ TEXT → texto

#Inserindo dados
#cursor.execute("""
#iNSERT INTO tarefas(titulo, status)
#VALUES ('Fazer site', 'Pendente')
#""")

#conectar.cursor.execute("SELECT id,titulo, status FROM tarefas")
#dados = conectar.cursor.fetchall()
#print(dados)

#conectar.conexao.commit() #Salvar mudanças
#conectar.conexao.close() #Fechar conexão, sempre fechar