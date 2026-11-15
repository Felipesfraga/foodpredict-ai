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
    pedidos = [] # lista com colchetes vazio para cadastrar pedidos do zero.

    #===========================================================================
    # 2. CADASTRO CONTÍNUO DE PEDIDOS (ENTRADA DE DADOS)
    #===========================================================================
    # While True de laço de repetição continua para cadastrar os dias
    while True:
        #len() mostra a todos pedidos separados em dias conforme acrescenta em mais pedidos.
        total_dias = len(pedidos)

        # Como lista está vazia, faz um if: de só uma pergunta para o primeiro dia e else: para os próximos dias. 
        # {total_dias +1} para ir adicionando todos os outros dias
        # .lower() transforma todos os caracteres de Maiusculos em minusculos
        # .strip() remove qualquer espaço se for adicionado
        if total_dias == 0:
            pergunta = input("Deseja cadastrar o primeiro dia de pedidos? (y/n): ").lower().strip()
        else:
            pergunta = input(f"Deseja cadastrar o dia {total_dias +1} de pedidos? (y/n): ").lower().strip()



        # Fluxo A: Cliente quer encerrar e ver os resultados
        if pergunta == "n":
            #Validação de crash: o cliente não pode sair sem ter pelo menos adicionado 1 dia
            if total_dias == 0:
                print("⚠ Atenção: você precisa cadastrar pelo menos 1 dia para calcular a média!\n")
                continue      # <--- Aqui o python pega o cursor da onde a gênte tá e joga para lá no começo do While True.

            break             # <--- Só lé quando a lista não estiver vazia ai ele sai do loop e vai para o código a baixo

        
        # Fluxo B: Cliente quer cadastrar dados
        if pergunta == "y":
            try:              #<--- Gaiola de proteção em caso escrever (abc) ele trava e evita de crashar e vai para o "except"
                novo_pedido = int(input(f"Digite a quantidade de pedidos do dia {total_dias +1}: "))

                if novo_pedido <0:
                    print("❌ Erro: Não são aceitos números negativos. Digite um valor válido.\n")

                else:
                    pedidos.append(novo_pedido)
                    print(f"✅ Sucesso: Dia {total_dias +1} cadastrado!\n")

            except ValueError:
                print("❌ Erro: Entrada inválida! Por favor digite apenas números inteiros.\n")


        # Fluxo C: Cliente digitou qualquer outra coisa inválida
        else:
            print ("⚠ Opcão inválida! por favor, digite apenas 'y' para Sim ou 'n' para Não.\n")
    return pedidos


def exibir_relatorio(lista_pedidos):  #<--- Toda seção (3, 4 e 5) usa 'lista_pedidos'
    #========================================================================
    # 3. RELATÓRIO GERAL (MÉDIA E RECORDES)
    #========================================================================
    print("===========================================================")
    print("                    FoodPredict AI                         ")
    print("                    SEUS RESULTADOS                        ")
    print("===========================================================")

    # Cálculo da média final com nmeros inteiros utilizando round
    media = calcular_media(lista_pedidos)

    # Descobrindo os maiores e menores valores
    maior_valor = max(lista_pedidos)
    menor_valor = min(lista_pedidos)

    # Cria uma lista vazia para quardar todos os dias que empatarem no recorde
    dias_maiores = []
    dias_menores = []

    # O enumerate() procura a lista e tenta achar os índices de todos os dias
    for indice, valor in enumerate(lista_pedidos):
        if valor == maior_valor:
            dias_maiores.append(indice +1)
            
        if valor == menor_valor:
            dias_menores.append(indice + 1)


    print(f"📊 Total dos dias monitorados: {len(lista_pedidos)} dias")
    print(f"📈 Histórico de pedidos registrados: {lista_pedidos}")
    print(f"🌟 A sua média atual é de: {media:.2f} pedidos por dia")
    print(f"🔥 Dia(s) com a maior quantidade de pedidos:  {dias_maiores} (com {maior_valor} pedidos)")
    print(f"🧊 Dia(s) com a menor quantidade de pedidos:  {dias_menores} (com {menor_valor} pedidos)")

    #==========================================================================
    # 4. ANÁLISE DE VARIAÇÃO ENTRE DIAS CONSECUTIVOS
    #==========================================================================

    # if len() evita de mostrar um relatório com a seção vazia (funciona só se tiver 2 dias ou mais).
    if len(lista_pedidos) > 1:
        print("\n---------------------------------------------------------")
        print("              ANÁLISE DE VARIAÇÃO DIÁRIA                   ")
        print("---------------------------------------------------------")


        # Criei 6 contadores zerados ANTES do "loop for" para não resertar a cada rodada.
        qtd_crescimento = 0
        qtd_queda = 0 
        qtd_estavel = 0     
        qtd_sem_movimento = 0 # <--- separa dias parados (0 para 0) de estabilidade real
        total_aumentos = 0  
        total_quedas = 0    

        # O range começa em indice 1 (Dia 2) para comparar com o dia anterior (i - 1)
        for i in range(1, len(lista_pedidos)):
            dia_atual = lista_pedidos[i]
            dia_anterior = lista_pedidos[i - 1]
            
            # PASSO 1: Proteção contra divizão por zero.
            # Aplicando formula para calcular porcentagem: Variação % = (((atual - anterior) / anterior ) * 100)
            if dia_anterior > 0:
                pct = round(((dia_atual - dia_anterior) / dia_anterior) * 100, 1)
                texto_pct = f"{pct:+}%" # Adicionando Variação, e ':+' adiciona o sinal de + ou - automaticamente e '%' a porcentagem

            else:
                texto_pct = "N/A - base zerada"


            #PASSO 2: "icone", "status" , "variação" , "var_text" em cada lugar para dar mais organização, em troca do print(f"...")
            # O 'i' é o indice do python(1, 2, 3...), e soma +1 que mostra o dia do cliente
            if dia_atual > dia_anterior:
                diferenca = dia_atual - dia_anterior
                icone = "📈"
                status = "Crescimento"
                var_texto = f"+{diferenca} pedidos"            
                qtd_crescimento += 1               # <--- Soma +1 no contador de crescimento
                total_aumentos  += diferenca       # <--- Adiciona o total de valor em crescimento


            elif dia_atual  < dia_anterior:
                diferenca = dia_anterior - dia_atual
                icone = "📉"
                status = "Queda"
                var_texto = f"-{diferenca} pedidos"
                qtd_queda += 1
                total_quedas += diferenca


            # Se não subiu e nem desceu, os dois dias são iguais.
            # O sinal de "==" e o "and" se as duas coisas são verdadeiras ao mesmo tempo.
            elif dia_atual == 0 and dia_anterior == 0:
                icone = "⏸️ "
                status = "Sem movimento"
                var_texto = "0 variação"
                texto_pct = "N/A - base zerada"
                qtd_sem_movimento += 1


            else:
                # Só chega aqui se os dois dias forem iguais E maiores que zero (ex: 30 para 30)
                icone = "➖"
                status = "Estável"
                var_texto = "0 variação"
                texto_pct = "0.0%"
                qtd_estavel += 1

                
            # UM ÚNICO PRINT ALINHADO AUTOMATICAMENTE:
            # ":02d" força 2 dígitos (ex: Dia 01, Dia 10)
            # ":<13" reserva 13 espaços fixos para status
            # ":<13" reserva 13 espaços fixos para quantidade de pedidos 
            print(f"{icone} Dia {i:02d} para Dia {i + 1:02d}: {status:<13} | ({var_texto:<13} | {texto_pct})")

    #=========================================================================
    # 5. Exibir placar final
    #=========================================================================
        # ":>4" alinha os números á direita
        print("\n---------- Resumo das Variações Diárias ----------")
        print(f"📈 Total de Intervalos em crescimento: {qtd_crescimento:>4}")
        print(f"📉 Total de Intervalos em queda:       {qtd_queda:>4}")
        print(f"➖ Total de Intervalos estaveis:       {qtd_estavel:>4}")
        print(f"⏸️  Total de Intervalos sem movimento:  {qtd_sem_movimento:>4}")
        print(f"📊 Total de Aumentos:                   {total_aumentos:>4}")
        print(f"📊 Total de Quedas:                     {total_quedas:>4}")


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
pedidos = cadastrar_pedidos()
exibir_relatorio(pedidos)