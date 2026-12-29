from typing import Literal
from pydantic import BaseModel

# Formato da resposta da IA
class Chamado(BaseModel):
    categoria: Literal["suporte", "financeiro", "comercial"]
    urgencia: Literal["baixa", "media", "alta"]
    resumo: str