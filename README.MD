# ⏰ Máquina do Tempo de Preços

> Descubra quanto um produto custava no passado e quanto isso vale hoje, corrigido pela inflação.

**Exemplo:** _"Um PS2 em 2002 custava R$ 900, que hoje equivale a R$ 4.200 — na época isso eram 4,5 salários mínimos."_

---

## ✨ Features

- 🔍 Consulta o preço histórico de um produto em um determinado ano
- 📈 Correção monetária automática pelo **IPCA** (índice oficial do IBGE)
- 💰 Comparação com o **salário mínimo** da época vs. o atual
- 📄 Documentação interativa via **Swagger UI**
- 🖥️ Página de demonstração com interface web simples

---

## 🛠️ Tech Stack

| Tecnologia | Uso |
|---|---|
| **Python 3.11+** | Linguagem principal |
| **FastAPI** | Framework web / API REST |
| **Uvicorn** | Servidor ASGI |
| **HTTPX** | Requisições HTTP para APIs externas |
| **Jinja2** | Templates HTML para a página de demo |

---

## 📁 Estrutura do Projeto

```
project/
├── app/
│   ├── main.py              # Entrypoint da aplicação FastAPI
│   ├── routers/
│   │   └── prices.py        # Endpoints da API
│   ├── services/
│   │   ├── inflation.py     # Integração com API do BCB (IPCA)
│   │   ├── minimum_wage.py  # Dados históricos do salário mínimo
│   │   └── products.py      # Catálogo de produtos e preços históricos
│   ├── models/
│   │   └── schemas.py       # Schemas Pydantic (request/response)
│   ├── templates/
│   │   └── index.html       # Página de demonstração
│   └── static/              # CSS/JS da página de demo
├── requirements.txt
├── .env.example
└── README.MD
```

---

## 🔌 API Endpoints

### `GET /api/v1/price`

Retorna o preço histórico de um produto, o valor corrigido pela inflação e a comparação com o salário mínimo.

**Query Parameters:**

| Parâmetro | Tipo | Obrigatório | Descrição |
|---|---|---|---|
| `product` | string | ✅ | Nome do produto (ex: `ps2`, `iphone-3g`) |
| `year` | int | ✅ | Ano de referência (ex: `2002`) |

**Exemplo de Request:**

```bash
curl "http://localhost:8000/api/v1/price?product=ps2&year=2002"
```

**Exemplo de Response:**

```json
{
  "product": "PlayStation 2",
  "year": 2002,
  "original_price": 900.00,
  "adjusted_price": 4200.00,
  "inflation_index": "IPCA",
  "inflation_accumulated": 366.7,
  "minimum_wage_then": {
    "value": 200.00,
    "equivalent_wages": 4.5
  },
  "minimum_wage_now": {
    "value": 1518.00,
    "equivalent_wages": 2.77
  }
}
```

### `GET /api/v1/products`

Lista todos os produtos disponíveis no catálogo.

```bash
curl "http://localhost:8000/api/v1/products"
```

### `GET /`

Página de demonstração com formulário interativo.

---

## 📊 Fontes de Dados

| Dado | Fonte | API |
|---|---|---|
| **IPCA** (inflação) | Banco Central do Brasil | [API BCB - SGS](https://dadosabertos.bcb.gov.br/) |
| **Salário mínimo** | Governo Federal | [API BCB - SGS (série 1619)](https://dadosabertos.bcb.gov.br/) |
| **Preços de produtos** | Catálogo curado | Dados pesquisados e mantidos no projeto |

---

## 🚀 Como Rodar

### Pré-requisitos

- Python 3.11+
- pip

### Instalação

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/maquina-do-tempo-precos.git
cd maquina-do-tempo-precos

# Crie e ative o ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Instale as dependências
pip install -r requirements.txt

# Copie as variáveis de ambiente
cp .env.example .env

# Rode o servidor
uvicorn app.main:app --reload
```

Acesse:
- **API Docs (Swagger):** http://localhost:8000/docs
- **Página de Demo:** http://localhost:8000/

---

## 🗺️ Roadmap

- [ ] Adicionar mais produtos ao catálogo (alimentos, veículos, imóveis)
- [ ] Suporte a múltiplos índices de inflação (IGP-M, INPC)
- [ ] Gráfico de evolução do preço ao longo dos anos
- [ ] Cache de respostas das APIs externas
- [ ] Testes automatizados com pytest
- [ ] Containerização com Docker
- [ ] Deploy em cloud (Railway / Render)

---

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.
