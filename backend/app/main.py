from fastapi import FastAPI, UploadFile, File, HTTPException
from schemas import Chamado
from classificar import classificar

app = FastAPI()

# Função para extrair o texto de um arquivo carregado
def extrair_texto(conteudo: bytes) -> str:
    try:
        return conteudo.decode("utf-8")
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="Erro ao decodificar o arquivo. Certifique-se de que o arquivo esteja em UTF-8.")


# Endpoint para analisar o arquivo enviado pelo usuário. Recebe um arquivo de texto, extrai seu conteúdo e classifica o chamado usando a função classificar.
@app.post("/analisar")
async def analisar(file: UploadFile = File(...)) -> Chamado:
    conteudo = await file.read()
    texto = extrair_texto(conteudo)
    return await classificar(texto)
