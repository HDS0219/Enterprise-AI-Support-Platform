
import pytest
import httpx
from fastapi import HTTPException
from fastapi.testclient import TestClient
from main import extrair_texto, app

# Cliente utilizado para testar os endpoints da API.
client = TestClient(app)


# Verifica se extrair_texto lança HTTPException 400 ao receber conteúdo que não seja UTF-8.
def test_extrair_texto_invalido():
    conteudo = b"\xff\xfe"

    with pytest.raises(HTTPException) as erro:
        extrair_texto(conteudo)

    assert erro.value.status_code == 400


# Verifica se uma rota inexistente retorna status HTTP 404.
def test_resposta_nao_encontrada():
    resposta = client.get("/hello")

    assert resposta.status_code == 404


# Verifica se o endpoint /analisar retorna a classificação esperada.
# A função classificar é substituída por uma versão simulada durante o teste.
def test_analisar_txt(monkeypatch):

    async def classificar_falso(texto):
        return {
            "categoria": "suporte",
            "urgencia": "baixa",
            "resumo": "Teste de resumo"
        }

    monkeypatch.setattr("main.classificar", classificar_falso)

    resposta = client.post(
        "/analisar",
        files={"file": ("teste.txt", b"Conteudo do arquivo")}
    )

    assert resposta.status_code == 200
    assert resposta.json() == {
        "categoria": "suporte",
        "urgencia": "baixa",
        "resumo": "Teste de resumo"
    }


# Verifica se o endpoint retorna status HTTP 503 quando o Ollama está indisponível.
# A chamada ao AsyncClient é substituída por uma função que simula uma falha de conexão.
def test_analisar_ollama_desligado(monkeypatch):

    async def chat_falso(self, **kwargs):
        raise httpx.ConnectError("Simulação de erro de conexão")

    monkeypatch.setattr("ollama.AsyncClient.chat", chat_falso)

    resposta = client.post(
        "/analisar",
        files={"file": ("teste.txt", b"Conteudo do arquivo")}
    )

    assert resposta.status_code == 503
