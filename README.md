# API de Classificação de Pulsar

API REST para classificar se um sinal de radiotelescópio corresponde a um **pulsar** ou não, usando regressão logística treinada com scikit-learn.

## Sobre o projeto

O modelo foi treinado com o dataset [HTRU2](https://archive.ics.uci.edu/ml/datasets/HTRU2), que contém 8 features derivadas de perfis integrados e da curva de dispersão (DM) de candidatos a pulsar. A API expõe um endpoint que recebe essas features e retorna a classificação (Pulsar / Não Pulsar) e a probabilidade associada.

## Pré-requisitos

- **Python 3.11**
- **Pipenv** (desenvolvimento local) ou **Docker** (execução em container)

## Executando localmente

### 1. Clone e entre na pasta do projeto

```bash
cd logistic-regression-radio-telescope
```

### 2. Crie o ambiente e instale as dependências

```bash
pipenv install
pipenv shell
```

### 3. Gere o modelo (se ainda não existir)

O modelo é treinado no notebook `pulsar_model.ipynb`. Execute o notebook e salve o arquivo `pulsar_model.pkl` na pasta `app/` (ou no diretório de onde você vai rodar a API).

### 4. Inicie a API

A partir da raiz do projeto, com o `pulsar_model.pkl` em `app/`:

```bash
cd app
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

A documentação interativa estará em: **http://localhost:8000/docs**

## Executando com Docker

Certifique-se de que o arquivo `pulsar_model.pkl` está em `app/` antes de buildar. Se estiver na raiz do projeto, copie:

```bash
copy pulsar_model.pkl app\pulsar_model.pkl
```

Build e execução:

```bash
docker build -t pulsar-api .
docker run -p 80:80 pulsar-api
```

A API ficará disponível em **http://localhost:80**

## Uso da API

### `POST /classify`

Recebe as 8 features do candidato a pulsar e retorna a classificação e a probabilidade.

**Corpo da requisição (JSON):**

| Campo | Tipo   | Descrição |
|-------|--------|-----------|
| `mean_of_the_integrated_profile` | float | Média do perfil integrado |
| `standard_deviation_of_the_integrated_profile` | float | Desvio padrão do perfil integrado |
| `excess_kurtosis_of_the_integrated_profile` | float | Curtose em excesso do perfil integrado |
| `skewness_of_the_integrated_profile` | float | Assimetria do perfil integrado |
| `mean_of_the_DM_curve` | float | Média da curva DM |
| `standard_deviation_of_the_DM_curve` | float | Desvio padrão da curva DM |
| `excess_kurtosis_of_the_DM_curve` | float | Curtose em excesso da curva DM |
| `skewness_of_the_DM_curve` | float | Assimetria da curva DM |

**Exemplo de requisição:**

```bash
curl -X POST "http://localhost:8000/classify" \
  -H "Content-Type: application/json" \
  -d '{
    "mean_of_the_integrated_profile": 140.0,
    "standard_deviation_of_the_integrated_profile": 55.0,
    "excess_kurtosis_of_the_integrated_profile": -0.2,
    "skewness_of_the_integrated_profile": 1.0,
    "mean_of_the_DM_curve": 3.5,
    "standard_deviation_of_the_DM_curve": 20.0,
    "excess_kurtosis_of_the_DM_curve": 5.0,
    "skewness_of_the_DM_curve": 100.0
  }'
```

**Exemplo de resposta:**

```json
{
  "pulsar": "Pulsar",
  "probability": 0.92
}
```

## Estrutura do projeto

```
logistic-regression-radio-telescope/
├── app/
│   ├── main.py              # FastAPI e rota de classificação
│   └── pulsar_model.pkl     # Modelo treinado (gerado pelo notebook)
├── datasets/
│   └── pulsar.csv           # Dataset HTRU2
├── pulsar_model.ipynb       # Treino e export do modelo
├── requirements-docker.txt  # Dependências para a imagem Docker
├── requirements.txt         # Dependências do ambiente de desenvolvimento
├── Pipfile
├── Dockerfile
└── README.md
```

## Tecnologias

- **FastAPI** – API REST
- **scikit-learn** – Regressão logística e pré-processamento
- **pandas** – Manipulação de dados (treino no notebook)
- **Pydantic** – Validação dos dados de entrada
- **uvicorn** – Servidor ASGI
