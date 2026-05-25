from fastapi import FastAPI, Query, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(
    title="API de Busca de CEP",
    description="Serviço para busca de CEP com filtros por bairro, cidade e localidade",
    version="1.0.0"
)

# Modelo reutilizável para CEP
class CEP(BaseModel):
    """Modelo de CEP com informações de localização"""
    id: int
    cep: str
    cidade: str
    bairro: str
    localidade: str


# Dados simulados para exemplo
ceps_database = [
    {"id": 1, "cep": "01310-100", "cidade": "São Paulo", "bairro": "Centro", "localidade": "SP"},
    {"id": 2, "cep": "01321-100", "cidade": "São Paulo", "bairro": "Bela Vista", "localidade": "SP"},
    {"id": 3, "cep": "20040020", "cidade": "Rio de Janeiro", "bairro": "Centro", "localidade": "RJ"},
    {"id": 4, "cep": "22250-040", "cidade": "Rio de Janeiro", "bairro": "Copacabana", "localidade": "RJ"},
    {"id": 5, "cep": "30130-100", "cidade": "Belo Horizonte", "bairro": "Centro", "localidade": "MG"},
]


@app.get(
    "/cep/{cep}",
    response_model=CEP,
    status_code=status.HTTP_200_OK,
    summary="Buscar CEP",
    tags=["CEP"]
)
def buscar_por_cep(cep: str):
    """
    Busca um CEP específico informando o CEP via path.
    
    - **cep**: O CEP a ser buscado (ex: 01310-100)
    
    Retorna um objeto com os atributos: ID, CEP, CIDADE, BAIRRO e LOCALIDADE.
    """
    for item in ceps_database:
        if item["cep"] == cep:
            return item
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"CEP {cep} não encontrado"
    )


@app.get(
    "/bairro/{bairro}",
    response_model=List[CEP],
    status_code=status.HTTP_200_OK,
    summary="Buscar por bairro",
    tags=["Bairro"]
)
def buscar_por_bairro(bairro: str):
    """
    Busca CEPs por bairro informando o bairro via path.
    
    - **bairro**: O bairro a ser buscado (ex: Centro)
    
    Retorna uma lista de objetos com os atributos: ID, CEP, CIDADE, BAIRRO e LOCALIDADE.
    """
    resultados = [item for item in ceps_database if item["bairro"].lower() == bairro.lower()]
    if not resultados:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Nenhum CEP encontrado para o bairro {bairro}"
        )
    return resultados


@app.get(
    "/cidade",
    response_model=List[CEP],
    status_code=status.HTTP_200_OK,
    summary="Buscar por cidade",
    tags=["Cidade"]
)
def buscar_por_cidade(cidade: str = Query(..., description="Nome da cidade a ser buscada")):
    """
    Busca CEPs por cidade informando a cidade via query parameter.
    
    - **cidade**: O nome da cidade a ser buscada (ex: São Paulo)
    
    Retorna uma lista de objetos com os atributos: ID, CEP, CIDADE, BAIRRO e LOCALIDADE.
    """
    resultados = [item for item in ceps_database if item["cidade"].lower() == cidade.lower()]
    if not resultados:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Nenhum CEP encontrado para a cidade {cidade}"
        )
    return resultados


@app.get(
    "/localidade",
    response_model=List[CEP],
    status_code=status.HTTP_200_OK,
    summary="Buscar por localidade",
    tags=["Localidade"]
)
def buscar_por_localidade(localidade: str = Query(..., description="Localidade (estado) a ser buscada")):
    """
    Busca CEPs por localidade (estado) informando a localidade via query parameter.
    
    - **localidade**: A localidade/estado a ser buscada (ex: SP)
    
    Retorna uma lista de objetos com os atributos: ID, CEP, CIDADE, BAIRRO e LOCALIDADE.
    """
    resultados = [item for item in ceps_database if item["localidade"].lower() == localidade.lower()]
    if not resultados:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Nenhum CEP encontrado para a localidade {localidade}"
        )
    return resultados


@app.get(
    "/",
    tags=["Root"]
)
def root():
    """
    Endpoint raiz que retorna informações sobre a API.
    """
    return {
        "mensagem": "API de Busca de CEP",
        "versao": "1.0.0",
        "documentacao": "/docs",
        "endpoints": {
            "buscar_por_cep": "GET /cep/{cep}",
            "buscar_por_bairro": "GET /bairro/{bairro}",
            "buscar_por_cidade": "GET /cidade?cidade=São Paulo",
            "buscar_por_localidade": "GET /localidade?localidade=SP"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
