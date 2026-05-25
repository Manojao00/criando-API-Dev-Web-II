# API de Busca de CEP

Documentação da API REST para busca de CEP com filtros por bairro, cidade e localidade.

## Recursos

A API oferece os seguintes recursos:

### 1. Buscar por CEP
- **Método**: GET
- **Endpoint**: `/cep/{cep}`
- **Parâmetro**: CEP via path
- **Retorno**: Um objeto JSON com os atributos: ID, CEP, CIDADE, BAIRRO e LOCALIDADE
- **Códigos de resposta**:
  - 200 - CEP encontrado com sucesso
  - 404 - CEP não encontrado

**Exemplo de requisição:**
```
GET /cep/01310-100
```

**Exemplo de resposta (200):**
```json
{
  "id": 1,
  "cep": "01310-100",
  "cidade": "São Paulo",
  "bairro": "Centro",
  "localidade": "SP"
}
```

### 2. Buscar por Bairro
- **Método**: GET
- **Endpoint**: `/bairro/{bairro}`
- **Parâmetro**: Bairro via path
- **Retorno**: Uma lista de objetos JSON com os atributos: ID, CEP, CIDADE, BAIRRO e LOCALIDADE
- **Códigos de resposta**:
  - 200 - Resultados encontrados com sucesso
  - 404 - Nenhum CEP encontrado para o bairro

**Exemplo de requisição:**
```
GET /bairro/Centro
```

**Exemplo de resposta (200):**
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
  }
]
```

### 3. Buscar por Cidade
- **Método**: GET
- **Endpoint**: `/cidade`
- **Parâmetro**: Cidade via query string
- **Retorno**: Uma lista de objetos JSON com os atributos: ID, CEP, CIDADE, BAIRRO e LOCALIDADE
- **Códigos de resposta**:
  - 200 - Resultados encontrados com sucesso
  - 404 - Nenhum CEP encontrado para a cidade

**Exemplo de requisição:**
```
GET /cidade?cidade=São Paulo
```

**Exemplo de resposta (200):**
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

### 4. Buscar por Localidade
- **Método**: GET
- **Endpoint**: `/localidade`
- **Parâmetro**: Localidade (estado) via query string
- **Retorno**: Uma lista de objetos JSON com os atributos: ID, CEP, CIDADE, BAIRRO e LOCALIDADE
- **Códigos de resposta**:
  - 200 - Resultados encontrados com sucesso
  - 404 - Nenhum CEP encontrado para a localidade

**Exemplo de requisição:**
```
GET /localidade?localidade=SP
```

**Exemplo de resposta (200):**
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

## Modelo Reutilizável

O modelo CEP é reutilizado em todos os recursos de busca:

```json
{
  "id": "integer",
  "cep": "string",
  "cidade": "string",
  "bairro": "string",
  "localidade": "string"
}
```

## Códigos HTTP

- **200** - GET, PUT, DELETE executados com sucesso
- **201** - Em requisições POST, quando um novo recurso é criado com sucesso
- **204** - Quando uma busca retorna nenhum registro, porém os dados informados estão corretos
- **400** - Em requisições cujas informações enviadas são inválidas (faltam campos, campos inválidos, etc.)
- **401** - Em requisições que o cliente não tem permissão de acesso ao recurso
- **403** - Em requisições cuja URI do determinado recurso seja inválida
- **404** - Qualquer outro código que siga o padrão HTTP

## Como executar

1. Instale as dependências:
```bash
pip install -r requirements.txt
```

2. Execute a aplicação:
```bash
python main.py
```

A API estará disponível em `http://localhost:8000`

## Documentação interativa

Acesse a documentação interativa do Swagger em: `http://localhost:8000/docs`
