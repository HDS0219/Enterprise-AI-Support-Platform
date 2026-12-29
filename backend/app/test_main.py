import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from main import extrair_texto, app

# Testes unitários para a função extrair_texto e para o endpoint /analisar do FastAPI.
client = TestClient(app)

# Teste para verificar se a função extrair_texto lança HTTPException com status 400 quando o conteúdo não é UTF-8.
def test_extrair_texto_invalido():
    conteudo = b"\xff\xfe"

    with pytest.raises(HTTPException) as erro:
        extrair_texto(conteudo)

    # Verificação se o status code da exceção é 400, indicando que houve um erro ao decodificar o arquivo.
    assert erro.value.status_code == 400

# test_resposta_nao_encontrada verifica se o endpoint /hello retorna um status code 404, indicando que a rota não foi encontrada.
def test_resposta_nao_encontrada():
    resposta = client.get("/hello")
    assert resposta.status_code == 404

# test_analisar_txt verifica se o endpoint /analisar retorna a resposta esperada quando um arquivo de texto é enviado.
# monkeypatch substitui a função classificar por uma versão falsa durante o teste.
def test_analisar_txt(monkeypatch):
    # classificar_falso simula a resposta da função classificar com valores pré-definidos.
    async def classificar_falso(texto):
        return {"categoria": "suporte", "urgencia": "baixa", "resumo": "Teste de resumo"}

    # Substitui a função classificar por classificar_falso durante o teste
    monkeypatch.setattr("main.classificar", classificar_falso)

    # Envia uma requisição POST para o endpoint /analisar com um arquivo de texto e verifica se a resposta é a esperada.
    resposta = client.post("/analisar", files={"file": ("teste.txt", b"Conteudo do arquivo")})
    # Verifica se o status code da resposta é 200, indicando sucesso na requisição.
    assert resposta.status_code == 200
    # Verifica se o conteúdo da resposta é igual ao dicionário esperado, confirmando que a função classificar foi chamada corretamente e retornou a resposta simulada.
    assert resposta.json() == {"categoria": "suporte", "urgencia": "baixa", "resumo": "Teste de resumo"}

# test_analisar_ollama_desligado verifica se o endpoint /analisar retorna corretamente um status code 503 quando ocorre um erro de conexão ao chamar a função classificar. 
# A função chat do AsyncClient é substituída por uma versão falsa que simula um erro de conexão.
def test_analisar_ollama_desligado(monkeypatch):
    # chat_falso simula um erro de conexão com o Ollama.
    # **kwargs é usado para capturar quaisquer argumentos adicionais passados para a função, mas não são utilizados na simulação do erro.
    async def chat_falso(self, **kwargs):
        raise ConnectionError("Simulação de erro de conexão")

    # Substitui a função chat do AsyncClient por chat_falso durante o teste
    monkeypatch.setattr("ollama.AsyncClient.chat", chat_falso)

    # Envia uma requisição POST para o endpoint /analisar com um arquivo de texto e verifica se a resposta é a esperada.
    resposta = client.post("/analisar", files={"file": ("teste.txt", b"Conteudo do arquivo")})
    assert resposta.status_code == 503