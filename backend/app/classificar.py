from fastapi import HTTPException
import httpx
from ollama import AsyncClient
from prompt import prompt_sistema
from schemas import Chamado

# Função para classificar o chamado usando o modelo de linguagem
# Na categoria modelo: str = coloque seu modelo aqui, por exemplo "qwen3.5:4b"
async def classificar(texto: str, modelo: str = "qwen3.5:4b") -> Chamado:
    try:
        # Chamada ao modelo de linguagem usando AsyncClient para classificar o chamado com base no texto fornecido.
        resposta = await AsyncClient().chat(
            model=modelo,
            messages=[
                {"role": "system", "content": prompt_sistema},
                {"role": "user", "content": texto},
            ],
            # Especifica o formato de saída esperado do modelo, que deve ser um JSON válido correspondente ao modelo Chamado.
            format=Chamado.model_json_schema(),
            think=False,
            options={"temperature": 0},
        )

        # Retorna a resposta validada como uma instância do modelo Chamado.
        return Chamado.model_validate_json(resposta.message.content)

    except httpx.ConnectError as e:
        # Captura erros de conexão e indica que o serviço está indisponível.
        print(f"Erro interno: {type(e).__name__} - {e}")
        raise HTTPException(
            status_code=503,
            detail="Serviço de classificação indisponível. Tente novamente mais tarde."
        )

    except httpx.TimeoutException as e:
        # Captura erros de timeout e indica que o serviço demorou demais para responder.
        print(f"Erro interno: {type(e).__name__} - {e}")
        raise HTTPException(
            status_code=504,
            detail="Tempo limite excedido ao classificar o chamado. Tente novamente."
        )