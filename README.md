# 🐍 FoodPredict AI

**Projeto pessoal em desenvolvimento | Python & MySQL | Persistência e Análise de Pedidos de Restaurantes**

## 📌 Sobre o projeto

O **FoodPredict AI** é um sistema desenvolvido em **Python** integrado ao **MySQL** para registro persistente, validação e análise estatística e temporal de pedidos diários de restaurantes, preparando uma base histórica confiável para futuras previsões de demanda.

O projeto está sendo construído de forma incremental, com boas práticas de engenharia de software, segurança de dados e versionamento registradas no GitHub ao longo dos estudos.

> **Estado atual:** o projeto ainda **não utiliza um modelo de Inteligência Artificial ou Machine Learning**. Atualmente, realiza análises estatísticas descritivas e temporais sobre o histórico persistido no MySQL; a modelagem preditiva é uma etapa futura do roadmap.

## ✅ Funcionalidades desenvolvidas

- Cadastro interativo e contínuo de pedidos diários com validação de datas reais no calendário (`AAAA-MM-DD`) via `datetime`
- Persistência de dados em banco relacional **MySQL** (`vendas_diarias`) substituindo o armazenamento temporário em memória
- Consulta cronológica do histórico completo diretamente do banco de dados
- Tratamento de exceções SQL e de aplicação (`IntegrityError` código `1062` para datas duplicadas, `ValueError` para entradas inválidas e falhas de conexão)
- Cálculos estatísticos: total de registros, soma de pedidos, média diária e recordes máximos/mínimos com identificação de empates
- Análise temporal entre dias estritamente consecutivos (`(data_atual - data_anterior).days == 1`), identificando e ignorando lacunas de dias sem registro para evitar distorções
- Modularização do sistema separando a camada de acesso a dados (`database.py`) da interface e regras de negócio (`main.py`)

## 📂 Estrutura do projeto

```text
foodpredict-ai/
├── main.py            # Ponto de entrada: interface de cadastro, validações e relatório analítico
├── database.py        # Camada de persistência: conexão MySQL, transações e consultas SQL
├── schema.sql         # Script DDL para criação do banco de dados, tabela e restrições
├── requirements.txt   # Lista de dependências Python com versões fixadas
├── .env.example       # Modelo público das variáveis de ambiente necessárias (sem senhas)
├── .gitignore         # Regras que impedem o envio de .env, .venv/ e __pycache__/ ao GitHub
└── README.md          # Documentação técnica e guia de execução do projeto
```

*(Nota: O arquivo `.env` real com as credenciais locais permanece apenas na máquina do desenvolvedor e nunca é publicado no repositório).*

## 🔒 Segurança e integridade dos dados

- **Proteção de credenciais:** As configurações sensíveis de acesso ao banco (`DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`) são carregadas via variáveis de ambiente (`python-dotenv`) a partir do arquivo `.env`, bloqueado pelo `.gitignore`.
- **Prevenção contra SQL Injection:** As instruções SQL que recebem valores externos utilizam **consultas parametrizadas (`%s`)**, evitando a concatenação direta de entradas do usuário.
- **Integridade no banco de dados:** A tabela `vendas_diarias` aplica restrições no nível do SGBD (`PRIMARY KEY`, `NOT NULL`, `UNIQUE` na coluna `data_venda` para impedir duplicidade e `CHECK (quantidade >= 0)` para bloquear valores negativos).
- **Controle transacional (ACID):** O `autocommit` permanece desativado; alterações só são gravadas após `conexao.commit()`, e qualquer falha dispara `conexao.rollback()` seguido de fechamento seguro de cursor e conexão no bloco `finally`.

## 🛠️ Tecnologias

- **Python 3** — linguagem principal da aplicação
- **MySQL** — sistema gerenciador de banco de dados relacional (persistência)
- **mysql-connector-python** e **python-dotenv** — driver de conexão e gerenciamento de variáveis de ambiente
- **Git e GitHub** — versionamento e registro da evolução
- **Machine Learning** — etapa futura, ainda não implementada

## 🗺️ Evolução do projeto

- [x] Primeiras operações com listas e cálculos
- [x] Cadastro interativo de pedidos
- [x] Validação de dados e tratamento de erros
- [x] Cálculos e análise descritiva básica
- [x] Modularização do código
- [x] Integração com MySQL e persistência de dados
- [x] Análise temporal com detecção de lacunas e tratamento de exceções SQL
- [ ] Ampliação e preparação dos dados históricos
- [ ] Implementação de um modelo de previsão (Machine Learning)
- [ ] Avaliação da qualidade das previsões
- [ ] Interface e/ou API REST (etapa futura)

## ▶️ Como executar

1. **Clone o repositório e entre na pasta do projeto:**
   ```bash
   git clone https://github.com/Felipesfraga/foodpredict-ai.git
   cd foodpredict-ai
   ```

2. **Crie e ative o ambiente virtual:**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. **Instale as dependências do projeto:**
   ```powershell
   python -m pip install -r requirements.txt
   ```

4. **Disponibilize o servidor MySQL e crie a estrutura do banco:**
   - Certifique-se de que o **MySQL Server** esteja ativo na sua máquina.
   - Execute o script `schema.sql` no seu cliente MySQL para criar o banco `foodpredict_ai` e a tabela `vendas_diarias`.

5. **Configure as variáveis de ambiente:**
   - Crie um arquivo chamado `.env` na raiz do projeto usando o `.env.example` como modelo e preencha sua senha real do MySQL.

6. **Execute a aplicação:**
   ```powershell
   python main.py
   ```

## 📝 Observações

Este é um projeto educacional em evolução. Os resultados atuais são análises estatísticas e temporais sobre dados históricos reais cadastrados e não devem ser apresentados como previsões produzidas por IA.

## 👨‍💻 Autor

**Felipe dos Santos Fraga** — estudante de Análise e Desenvolvimento de Sistemas.

[Meu perfil no GitHub](https://github.com/Felipesfraga)

[Meu perfil do Linkedin](https://www.linkedin.com/in/felipesfraga/)
