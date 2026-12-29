import asyncio
import time
from classificar import classificar
from casos import CASOS

# Função para rodar os casos de teste e calcular a precisão do modelo
async def rodar():
    # Variáveis para armazenar os resultados
    acertos_categoria = 0
    acertos_urgencia = 0
    tempo_total = 0

    # Loop pelos casos de teste
    for caso in CASOS:
        # Variável para medir o tempo de execução da classificação
        inicio = time.perf_counter()
        # Chamada da função classificar para obter a resposta do modelo
        resposta = await classificar(caso["texto"])
        # Cálculo do tempo total de execução
        tempo_total += time.perf_counter() - inicio

        # Comparação da resposta do modelo com os valores esperados (categoria e urgência)
        if resposta.categoria == caso["categoria"]:
            # Incremento do contador de acertos de categoria
            acertos_categoria += 1
        else:
            # Impressão de mensagem de erro caso a categoria esteja incorreta
            print("ERRO DE CATEGORIA:", caso["texto"])
            print(f"  esperado: {caso['categoria']} | veio: {resposta.categoria}")

        if resposta.urgencia == caso["urgencia"]:
            acertos_urgencia += 1
        else:
            # Impressão de mensagem de erro caso a urgência esteja incorreta
            print("ERRO DE URGÊNCIA:", caso["texto"])
            print(f"  esperado: {caso['urgencia']} | veio: {resposta.urgencia}")

    total = len(CASOS)
    # Impressão dos resultados finais, incluindo acertos de categoria, acertos de urgência e tempo médio de execução
    print()
    print(f"Categoria: {acertos_categoria} de {total} ({acertos_categoria / total:.0%})")
    print(f"Urgência: {acertos_urgencia} de {total} ({acertos_urgencia / total:.0%})")
    print(f"Tempo médio: {tempo_total / total:.2f}s")

# Execução da função rodar() usando asyncio
asyncio.run(rodar())