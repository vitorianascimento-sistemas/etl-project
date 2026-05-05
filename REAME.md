# 🚀 ETL com IA — Geração de Mensagens Personalizadas

Este projeto implementa um pipeline **ETL (Extract, Transform, Load)** utilizando Python e Inteligência Artificial para gerar mensagens personalizadas a partir de dados de usuários.

O foco principal não é apenas a ferramenta, mas sim o **fluxo de dados** e a organização de um pipeline real de engenharia de dados.

---

## 🧠 Objetivo

Simular um cenário onde uma instituição (ex: banco) deseja enviar mensagens personalizadas para seus clientes, utilizando IA para enriquecer os dados.

---

## ⚙️ Arquitetura do Projeto

```bash
etl-project/
│
├── dados/
│   ├── input.csv        # Dados de entrada
│   └── output.csv       # Dados processados
│
├── src/
│   ├── extract.py       # Extração dos dados
│   ├── transform.py     # Enriquecimento com IA
│   ├── load.py          # Persistência dos dados
│   └── main.py          # Orquestração do pipeline
│
├── .env                 # Variáveis de ambiente (API Key)
├── requirements.txt
└── README.md
```

---

## 🔄 Fluxo ETL

1. **Extração (Extract)**
   Leitura de dados a partir de um arquivo CSV.

2. **Transformação (Transform)**
   Uso de IA (Gemini API) para gerar mensagens personalizadas para cada usuário.

3. **Carregamento (Load)**
   Escrita dos dados enriquecidos em um novo arquivo CSV.

---

## 📥 Exemplo de Entrada (`input.csv`)

```csv
nome,conta,cartao
Vitória,12345,5432
Ana,67890,9876
Carlos,11111,2222
```

---

## 📤 Exemplo de Saída (`output.csv`)

```csv
nome,conta,cartao,mensagem
Vitória,12345,5432,"Comece hoje a investir e construa seu futuro financeiro!"
```

---

## 🤖 Integração com IA

O projeto utiliza a API do Google Gemini para gerar mensagens dinâmicas com base nos dados dos usuários.

Exemplo de prompt utilizado:

```text
Você é um especialista em marketing bancário.
Crie uma mensagem curta (máx 100 caracteres) sobre investimentos.
```

---

## ▶️ Como Executar

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/etl-project.git
cd etl-project
```

---

### 2. Crie o ambiente virtual

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

---

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

---

### 4. Configure a variável de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
GEMINI_API_KEY=sua_chave_aqui
```

---

### 5. Execute o pipeline

```bash
python src/main.py
```

---


## 🧠 Tecnologias Utilizadas

* Python
* Pandas
* Gemini API
* Dotenv

---

## 💡 Aprendizados

Este projeto demonstra:

* Construção de pipelines ETL
* Integração com APIs de IA
* Manipulação de dados com Pandas
* Organização de código em camadas
* Tratamento de erros em sistemas reais

---

## 📌 Observação

Caso a API esteja indisponível, o projeto pode ser adaptado para utilizar:

* dados mockados
* geração de mensagens local

---

## 👩‍💻 Autora

Vitória
Analista de Sistemas Pleno | Estudante de Cibersegurança e Embarcados
