from datetime import datetime
import mysql.connector
from database import cadastrar_venda, listar_vendas

#==========================================================================
# 1. INICIALIZAÇÃO E FUNÇÕES DO SISTEMA (FOOFPREDICT AI)
#==========================================================================
def exibir_boas_vindas():                 
    print("===========================================================")
    print("                  CADASTROS DE PEDIDOS                     ")
    print("                     Bem-vindo(a)                          ")
    print("                   (FoodPredict AI)                        ")
    print("===========================================================")
    print("            Olá! Vamos organizar seus pedidos.             ")


def calcular_media(lista_pedidos):   #<--- recebe lista como parametro
    resultado = round(sum(lista_pedidos) / len(lista_pedidos), 2)
    return resultado                 #<--- devolve resultado calculado


def cadastrar_pedidos():
    #===========================================================================
    # 2. CADASTRO CONTÍNUO DE PEDIDOS (PERSISTÊNCIA NO MYSQL)
    #===========================================================================
    # While True de laço de repetição continua para cadastrar os dias
    while True:
        # .lower() transforma todos os caracteres de Maiusculos em minusculos .strip() remove qualquer cacactere espaço
        pergunta = input("Deseja cadastrar pedidos? (y/n): ").lower().strip()

        # Fluxo A: Cliente quer encerrar e ver os resultados
        if pergunta == "n":

            break     # <--- Sai do loop imediatamente

        
        # Fluxo B: Cliente quer cadastrar dados no MySQL
        elif pergunta == "y":
            #PASSO 1: Solicita e valida a data real usando datetime
            data_texto = input("Digite a data (AAAA-MM-DD): ").strip()
            try:              #<--- Gaiola de proteção, strptime e verifica a existencia do calendario

                data_valida = datetime.strptime(data_texto, "%Y-%m-%d").date()


            except ValueError:

                print("❌ Erro: Entrada inválida! Use o formato AAAA-MM-DD com uma data real.\n")
                continue      #<--- Volta para o início do while


            #PASSO 2: Solicita e valida a quantidade de pedidos
            try:
                novo_pedido = int(input("Digite a quantidade de pedidos: "))

                if novo_pedido < 0:
                    print("❌ Erro: Não são aceitos números negativos. Digite um valor válido.")

                else:      #<--- Envia os dados validados para o MySQL através do database.py
                    cadastrar_venda(data_valida, novo_pedido)
                    print("✅ Venda cadastrada com sucesso!")


            except ValueError:
                print("❌ Erro: Entrada inválida! Por favor digite apenas números inteiros.")

            except mysql.connector.Error as erro:
                #Identifica especificamente o código 1062 (violação de chave UNIQUE)
                if erro.errno == 1062:
                    print(f"⚠ Aviso: já existe um registro cadastrado para a data {data_valida}.")

                else: 
                    print(f"❌ Erro no banco de dados (Código {erro.errno}): {erro.msg}")


        # Fluxo C: Opção de entrada invalida no menu y/n
        else:
            print ("⚠ Opcão inválida! por favor, digite apenas 'y' para Sim ou 'n' para Não.\n")
    


def exibir_relatorio(historico):  #<--- historico é o parametro que pega lá da lista do database.py
    #========================================================================
    # 3. PROCESSAMENTO DE DADOS E ESTATÍSTICAS BÁSICAS
    #========================================================================
    print("===========================================================")
    print("                    FoodPredict AI                         ")
    print("                SEUS RELATÓRIOS DE VENDAS                  ")
    print("===========================================================")

    # Proteção contra divisão por zero caso o banco de dados esteja vazio
    if len(historico) == 0:
        print("Nenhum registro encontrado no banco de dados.")
        return      #<--- Encerra a função com segurança antes de qualquer cálculo

    # List Comprehension: extrai apenas as quantidades das tuplas (data,qtd)
    #isso permite reutilizar calcular_media() sem alterála
    quantidades = [qtd for _, qtd in historico]
    total_pedidos = sum(quantidades)
    media = calcular_media(quantidades)

    print("Histórico registrado:")
    for data, qtd in historico:
        print(f" - {data}: {qtd} pedidos")

    print(f"\nTotal de registros: {len(historico)} dias")
    print(f"Total de pedidos: {total_pedidos}")
    print(f"Média diária: {media:.2f} pedidos")

    # ==========================================================
    # 4. IDENTIFICAÇÃO DE RECORDES (MÁXIMOS E MÍNIMOS COM EMPATES)
    # ==========================================================
    # Descobrindo os maiores e menores valores
    maior_valor = max(quantidades)
    menor_valor = min(quantidades)

    # Cria uma lista Comprehension para quardar todos os dias que empatarem no recorde
    datas_maior = [str(data) for data, qtd in historico if qtd == maior_valor]
    datas_menor = [str(data) for data, qtd in historico if qtd == menor_valor]

    print(f"\nRecorde máximo: {maior_valor} pedidos (Data(s): {', '.join(datas_maior)})")
    print(f"Recorde mínimo: {menor_valor} pedidos (Data(s): {', '.join(datas_menor)})")

    #==========================================================================
    # 5. ANÁLISE DE VARIAÇÃO ENTRE DIAS CONSECUTIVOS
    #==========================================================================

    # if len() evita de mostrar um relatório com a seção vazia (funciona só se tiver 2 dias ou mais).
    if len(historico) > 1:
        print("\n---------------------------------------------------------")
        print("       ANÁLISE DE  CRESCIMENTO E VARIAÇÃO DIÁRIA         ")
        print("---------------------------------------------------------")


        # Criei 7 contadores zerados ANTES do "loop for" para não resertar a cada rodada.
        total_aumentos = 0
        total_quedas = 0 
        dias_estaveis = 0     
        intervalos_lacuna = 0 # <--- separa dias parados (0 para 0) de estabilidade real
        qtd_sem_movimento = 0
        qtd_crescimento = 0
        qtd_queda = 0

          
           

        # O range começa em indice 1 (Dia 2) para comparar com o registro anterior (i - 1)
        for i in range(1, len(historico)):
            data_anterior, qtd_anterior = historico [i - 1]
            data_atual, qtd_atual = historico[i]

            #Calcula a diferença real em dias do calendário entre os dois registros
            dias_diferenca = (data_atual - data_anterior).days

            #Verifica se existe lacuna (intervalo maior que 1 dia consecutivo)
            if dias_diferenca > 1:
                dias_faltantes = dias_diferenca - 1
                print(f"⚠ {data_anterior} -> {data_atual}: Lacuna de {dias_faltantes} dia(s) ausente(s) (variação diária ignorada)")
                
                intervalos_lacuna += 1

                continue    #<---Pula a contabilização de crescimento/queda para este intervalo


            #Cálculo nomal apenas para dias estritamente consecutivos (dias_diferenca == 1)
            if qtd_anterior > 0:
                variacao_percentual = ((qtd_atual - qtd_anterior) / qtd_anterior) * 100
                texto_pct = f"{variacao_percentual:+.2f}%"

            else:
                texto_pct = "N/A - base zerada"

            #PASSO: "icone", "status" , "variação" , "var_text" em cada lugar para dar mais organização, em troca do print(f"...")
            # O 'i' é o indice do python(1, 2, 3...), e soma +1 que mostra o dia do cliente
            if qtd_atual > qtd_anterior:
                diferenca = qtd_atual - qtd_anterior
                icone = "📈"
                status = "Crescimento"
                var_texto = f"+{diferenca} pedidos"            
                qtd_crescimento += 1               # <--- Soma +1 no contador de crescimento
                total_aumentos  += diferenca       # <--- Adiciona o total de valor em crescimento


            elif qtd_atual  <  qtd_anterior:
                diferenca = qtd_anterior - qtd_atual
                icone = "📉"
                status = "Queda"
                var_texto = f"-{diferenca} pedidos"
                qtd_queda += 1
                total_quedas += diferenca


            # Se não subiu e nem desceu, os dois dias são iguais.
            # O sinal de "==" e o "and" se as duas coisas são verdadeiras ao mesmo tempo.
            elif qtd_atual == 0 and qtd_anterior == 0:
                icone = "⏸️ "
                status = "Sem movimento"
                var_texto = "0 variação"
                texto_pct = "N/A - base zerada"
                qtd_sem_movimento += 1


            else:
                diferenca = 0
                icone = "➖"
                status = "Estável"
                var_texto = "0 variação"
                texto_pct = "0.0%"
                dias_estaveis += 1

                
            # UM ÚNICO PRINT ALINHADO AUTOMATICAMENTE:
            # ":02d" força 2 dígitos (ex: Dia 01, Dia 10)
            # ":<13" reserva 13 espaços fixos para status
            # ":<13" reserva 13 espaços fixos para quantidade de pedidos 
            print(f"{icone} {data_anterior} -> {data_atual} | {status:<13} | ({var_texto:<13} | {texto_pct})")

    #=========================================================================
    # 5. Exibir placar final
    #=========================================================================
        # ":>4" alinha os números á direita
        print("\n---------- Resumo das Variações Diárias ----------")
        print(f"📈 Total de Intervalos em crescimento:{qtd_crescimento:>4}")
        print(f"📉 Total de Intervalos em queda:      {qtd_queda:>4}")
        print(f"➖ Total de Intervalos estaveis:      {dias_estaveis:>4}")
        print(f"⏸️  Total de Intervalos sem movimento: {qtd_sem_movimento:>4}")
        print(f"⚠️  Intervalos com lacunas ignorados:  {intervalos_lacuna:>4}")
        print(f"📊 Total de Aumentos:                  {total_aumentos:>4}")
        print(f"📊 Total de Quedas:                    {total_quedas:>4}")


        variacao_liquida = total_aumentos - total_quedas

        # Criei está função para se for maior que 0 usa "+", se for 0 evita de adicionar "+0" quando o saldo liquido for neutro
        texto_liq = f"{variacao_liquida:+}" if variacao_liquida > 0 else f"{variacao_liquida}"  # <--- O (:+) é para adicionar o sinal "+" no resultado positivo
        print(f"📊 Variação Liquida:                    {texto_liq:>4}")



    else:
        print("\n❗ Cadastre pelo menos 2 dias para visualizar a tendência de variação.")
    

    print("\n=========================================================")
    print("     Obrigado por usar o FoodPredict AI Até a próxima.     ")
    print("=========================================================")


#========================================================================
# 6. FLUXO PRINCIPAL (EXECUÇÃO DO PROGRAMA)
#========================================================================
exibir_boas_vindas()
cadastrar_pedidos()

#Tenta buscar o histórico no MySQL e exibir o relatório com tratamento de falha
try:
    historico_atualizado = listar_vendas()
    exibir_relatorio(historico_atualizado)

except mysql.connector.Error as erro:
    print(f"\n❌ Erro ao carregar o histórico de vendas no banco de dados (Código {erro.errno}): {erro.msg}")
    print(f"Verifique se o servidor MySQL está ativo e tente novamente.")