# Documentação dos Endpoints da API de CEP

## Sumário dos Recursos

| Recurso | Método | Endpoint | Parâmetro | Tipo |
|---------|--------|----------|-----------|------|
| Buscar por CEP | GET | `/cep/{cep}` | cep | Path |
| Buscar por Bairro | GET | `/bairro/{bairro}` | bairro | Path |
| Buscar por Cidade | GET | `/cidade` | cidade | Query |
| Buscar por Localidade | GET | `/localidade` | localidade | Query |

---

## 1️⃣ GET /cep/{cep} - Buscar por CEP

**Descrição:** Busca um CEP específico informando o CEP via path.

**Parâmetro:**
- `cep` (path) - O CEP a ser buscado (ex: 01310-100)

**Retorno:** Um objeto JSON com os atributos: ID, CEP, CIDADE, BAIRRO e LOCALIDADE.

**Códigos de Resposta:**
- ✅ **200** - CEP encontrado com sucesso
- ❌ **404** - CEP não encontrado

**Exemplo de Requisição:**
```bash
curl http://localhost:8000/cep/01310-100
```

**Exemplo de Resposta (200):**
```json
{
  "id": 1,
  "cep": "01310-100",
  "cidade": "São Paulo",
  "bairro": "Centro",
  "localidade": "SP"
}
```

**Exemplo de Resposta (404):**
```json
{
  "detail": "CEP 99999-999 não encontrado"
}
```

---

## 2️⃣ GET /bairro/{bairro} - Buscar por Bairro

**Descrição:** Busca CEPs por bairro informando o bairro via path.

**Parâmetro:**
- `bairro` (path) - O bairro a ser buscado (ex: Centro)

**Retorno:** Uma lista de objetos JSON com os atributos: ID, CEP, CIDADE, BAIRRO e LOCALIDADE.

**Códigos de Resposta:**
- ✅ **200** - Resultados encontrados com sucesso
- ❌ **404** - Nenhum CEP encontrado para o bairro

**Exemplo de Requisição:**
```bash
curl http://localhost:8000/bairro/Centro
```

**Exemplo de Resposta (200):**
```json
[
  {
    "id": 1,
    "cep": "01310-100",
    "cidade": "São Paulo",
    "bairro": "Centro",
    "localidade": "SP"
  },
  {
    "id": 3,
    "cep": "20040020",
    "cidade": "Rio de Janeiro",
    "bairro": "Centro",
    "localidade": "RJ"
  },
  {
    "id": 5,
    "cep": "30130-100",
    "cidade": "Belo Horizonte",
    "bairro": "Centro",
    "localidade": "MG"
  }
]
```

---

## 3️⃣ GET /cidade - Buscar por Cidade

**Descrição:** Busca CEPs por cidade informando a cidade via query parameter.

**Parâmetro:**
- `cidade` (query) - Nome da cidade a ser buscada (ex: São Paulo)

**Retorno:** Uma lista de objetos JSON com os atributos: ID, CEP, CIDADE, BAIRRO e LOCALIDADE.

**Códigos de Resposta:**
- ✅ **200** - Resultados encontrados com sucesso
- ❌ **404** - Nenhum CEP encontrado para a cidade

**Exemplo de Requisição:**
```bash
curl "http://localhost:8000/cidade?cidade=São Paulo"
```

**Exemplo de Resposta (200):**
```json
[
  {
    "id": 1,
    "cep": "01310-100",
    "cidade": "São Paulo",
    "bairro": "Centro",
    "localidade": "SP"
  },
  {
    "id": 2,
    "cep": "01321-100",
    "cidade": "São Paulo",
    "bairro": "Bela Vista",
    "localidade": "SP"
  }
]
```

---

## 4️⃣ GET /localidade - Buscar por Localidade

**Descrição:** Busca CEPs por localidade (estado) informando a localidade via query parameter.

**Parâmetro:**
- `localidade` (query) - Localidade/estado a ser buscada (ex: SP)

**Retorno:** Uma lista de objetos JSON com os atributos: ID, CEP, CIDADE, BAIRRO e LOCALIDADE.

**Códigos de Resposta:**
- ✅ **200** - Resultados encontrados com sucesso
- ❌ **404** - Nenhum CEP encontrado para a localidade

**Exemplo de Requisição:**
```bash
curl "http://localhost:8000/localidade?localidade=SP"
```

**Exemplo de Resposta (200):**
```json
[
  {
    "id": 1,
    "cep": "01310-100",
    "cidade": "São Paulo",
    "bairro": "Centro",
    "localidade": "SP"
  },
  {
    "id": 2,
    "cep": "01321-100",
    "cidade": "São Paulo",
    "bairro": "Bela Vista",
    "localidade": "SP"
  }
]
```

---

## 📋 Modelo Reutilizável: CEP

O modelo CEP é reutilizado em todos os recursos de busca com a seguinte estrutura:

```json
{
  "id": "integer",
  "cep": "string",
  "cidade": "string",
  "bairro": "string",
  "localidade": "string"
}
```

**Atributos:**
- **id** (integer) - Identificador único do registro
- **cep** (string) - Código de Endereçamento Postal
- **cidade** (string) - Nome da cidade
- **bairro** (string) - Nome do bairro
- **localidade** (string) - Localidade ou estado (sigla)

---

## 📊 Códigos HTTP

| Código | Descrição |
|--------|-----------|
| **200** | GET, PUT, DELETE executados com sucesso |
| **201** | Em requisições POST, quando um novo recurso é criado com sucesso |
| **204** | Quando uma busca retorna nenhum registro, porém os dados informados estão corretos |
| **400** | Em requisições cujas informações enviadas são inválidas (faltam campos, campos inválidos, etc.) |
| **401** | Em requisições que o cliente não tem permissão de acesso ao recurso |
| **403** | Em requisições cuja URI do determinado recurso seja inválida |
| **404** | Recurso não encontrado |

---

## 🚀 Como Executar

1. **Instale as dependências:**
```bash
pip install -r requirements.txt
```

2. **Execute a aplicação:**
```bash
python main.py
```

3. **A API estará disponível em:**
   - URL: `http://localhost:8000`
   - Swagger UI: `http://localhost:8000/docs`
   - ReDoc: `http://localhost:8000/redoc`

---

## 📖 Documentação Interativa

A documentação interativa do Swagger está disponível em: **`http://localhost:8000/docs`**

Lá você pode testar todos os endpoints de forma interativa!
