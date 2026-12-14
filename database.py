import os
import mysql.connector
from dotenv import load_dotenv

# Carrega as variáveis de ambiente do arquivo .env para a memória
load_dotenv()

def conectar_banco():
    # Cria e retorna a conexão com o MySQL usando as credenciais seguras
    conexao = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )
    return conexao

def cadastrar_venda(data_venda, quantidade):

    # Inicializamos como None para evitar UnboundLocalError no finally caso a conexão falhe
    conexao = None
    cursor = None

    try:

        #1. Obtém uma conexão usando a função existente
        conexao = conectar_banco()
        #2.Cria o cursor responsavel por executar comandos SQL
        cursor = conexao.cursor()

        #3. Monta a instrução SQL parametrizada (segura contra SQL Injection)
        sql = "INSERT INTO vendas_diarias (data_venda, quantidade) VALUES (%s, %s)"
        valores = (data_venda, quantidade)

        #4. Executa o comando enviado a SQL e a tupla de valores separadamente
        cursor.execute(sql, valores)

        #5. Confirma a transação para salvar definitivamente no banco
        conexao.commit()

    except mysql.connector.Error:
        # 6. Se qualquer erro do MySQL ocorrer, desfaz a transação pendente (Atomicidade)
        if conexao:
            conexao.rollback()

        # 7. Relança a exceção original para que o main.py saiba que houve falha
        raise

    finally:
        # 8. Garante o fechamento seguro dos recursos, ocorra erro ou não
        if cursor:
            cursor.close()    #9. <--- Fecha o cursor e a conexão para não consumir memoria.
        if conexao and conexao.is_connected():
            conexao.close()
       
    

def listar_vendas():

    # Inicializamos como None para evitar UnboundLocalError no finally caso a conexão falhe
    conexao = None
    cursor = None

    try:
    
        #1. Abre a conexão com o banco e cria o cursor
        conexao = conectar_banco()
        cursor = conexao.cursor()

        #2. Executa a consulta trazendo data e quantidade em ordem cronológica
        sql = "SELECT data_venda, quantidade FROM vendas_diarias ORDER BY data_venda ASC"
        cursor.execute(sql)

        #3. Recupera todas as linhas como uma lista de tuplas
        resultados = cursor.fetchall()

        return resultados


    except mysql.connector.Error:

        #4. Relança a exceção para que o main.py saiba que houve falha na leitura
        raise

    finally:
        #5. Garante o fechamento seguro dos recursos mesmo se o fetchall() falhar

        if cursor:
            cursor.close()

        if conexao and conexao.is_connected():
            conexao.close()


# Bloco de teste executado apenas quando rodamos o database.py diretamente
if __name__ == "__main__":
    historico = listar_vendas()

    for data, quantidade in historico:
        print(f"Data: {data} | Quantidade {quantidade}")