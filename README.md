# Enterprise AI Support Platform

Plataforma de atendimento corporativo com Inteligência Artificial, desenvolvida para automatizar a classificação de chamados e estruturar informações a partir de solicitações de clientes.

O projeto está em desenvolvimento incremental, com foco na integração de modelos de linguagem, APIs, validação de dados e automação de fluxos de negócio.

## Objetivo

Desenvolver uma aplicação backend capaz de utilizar modelos de linguagem para interpretar solicitações de clientes, estruturar informações e auxiliar no processamento de chamados.

O projeto busca explorar aplicações práticas de IA, validação de dados, integração entre serviços, testes automatizados e avaliação de modelos.

## Funcionalidades implementadas

- API REST desenvolvida com FastAPI.
- Endpoint `POST /analisar` para recebimento de arquivos de texto.
- Integração com modelos locais através do Ollama.
- Classificação automática de chamados por categoria e urgência.
- Geração de resumo objetivo do conteúdo do chamado.
- Resposta estruturada em JSON.
- Validação da saída do modelo utilizando Pydantic.
- Tratamento de arquivos com codificação inválida.
- Tratamento de falhas de conexão com o serviço de IA.
- Testes automatizados com Pytest.
- Script de avaliação para comparar modelos utilizando casos com classificação esperada.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| FastAPI | Desenvolvimento da API REST |
| Ollama | Execução e integração com modelos de linguagem locais |
| Qwen | Modelos utilizados na classificação |
| Pydantic | Validação e estruturação dos dados |
| Pytest | Testes automatizados |
| HTTPX | Comunicação HTTP e tratamento de erros |

## Arquitetura atual

O projeto utiliza uma organização modular, separando as responsabilidades da aplicação.

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | API, recebimento de arquivos e extração do texto |
| `classificar.py` | Integração com o modelo de linguagem e validação da resposta |
| `prompt.py` | Instruções e critérios de classificação |
| `schemas.py` | Definição do formato esperado da resposta |
| `casos.py` | Casos de avaliação e classificações esperadas |
| `rodar_casos.py` | Execução da avaliação e cálculo dos resultados |
| `test_main.py` | Testes automatizados da API e de seus comportamentos |

## Classificação de chamados

O classificador identifica três categorias:

- `suporte`: problemas técnicos e dificuldades de utilização do sistema.
- `financeiro`: pagamentos, cobranças, faturas e outras questões financeiras.
- `comercial`: produtos, serviços, planos, preços e oportunidades comerciais.

A urgência é definida com base no impacto descrito pelo cliente:

- `alta`: situações com interrupção de atividades essenciais, perdas financeiras em andamento ou riscos relevantes envolvendo dados.
- `media`: problemas concretos que prejudicam o trabalho, mas permitem alguma continuidade operacional.
- `baixa`: dúvidas, consultas, solicitações e situações sem impacto operacional ativo identificado.

A resposta contém os campos `categoria`, `urgencia` e `resumo`, com estrutura validada através de um schema Pydantic.

## Pré-requisitos

- Python 3.11 ou superior.
- Dependências instaladas a partir do `requirements.txt`.
- Ollama instalado e em execução.

### Modelos locais

Atualmente, a aplicação utiliza o Ollama para executar modelos de linguagem localmente.

Exemplo de instalação do modelo utilizado:

```bash
ollama pull qwen3.5:4b
```

O modelo pode ser alterado conforme a configuração da aplicação e os recursos disponíveis no ambiente.

### Provedores externos

Como possibilidade de expansão, estão previstas integrações com provedores externos de modelos de linguagem, como:

- OpenAI (GPT)
- Anthropic (Claude)
- Google (Gemini)

Essas integrações exigirão uma chave de API válida, configuração das credenciais no ambiente da aplicação e adaptações na camada responsável pela comunicação com os modelos.

**Observação:** a implementação atual utiliza exclusivamente o Ollama. O suporte a provedores externos está previsto para etapas futuras do desenvolvimento.

## Como executar

### Instalação

Clone o repositório e acesse a pasta do projeto.

Crie e ative um ambiente virtual:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Baixe o modelo utilizado:

```bash
ollama pull qwen3.5:4b
```

Inicie a API:

```bash
cd backend/app
fastapi dev main.py
```

A documentação interativa da API estará disponível em:

http://127.0.0.1:8000/docs

### Executar os testes

Na pasta do backend:

```bash
python -m pytest -v
```

### Avaliar os modelos

Com o Ollama em execução e os modelos disponíveis, acesse a pasta que contém `rodar_casos.py` e execute:

```bash
python rodar_casos.py
```

O script compara as classificações geradas com os resultados esperados, calcula a taxa de acerto por categoria e urgência e mede o tempo médio de execução.

## Resultados da avaliação

### Avaliação dos modelos

Foram comparados dois modelos da família Qwen 3.5:

| Modelo | Taxa de acerto da categoria | Taxa de acerto da urgência | Tempo médio |
|---|---:|---:|---:|
| Qwen 3.5 4B | 96% | 96% | 5,61 s |
| Qwen 3.5 2B | 73% | 62% | 3,16 s |

### Critério de escolha dos modelos

A escolha dos modelos considerou principalmente as limitações de hardware para executar a inferência localmente. Por esse motivo, foram selecionadas as versões 2B e 4B da família Qwen 3.5, que permitiram realizar os testes dentro dos recursos disponíveis.

A avaliação inicial ficou restrita a esses dois modelos, também pela familiaridade com a família Qwen e pela viabilidade de realizar os testes no ambiente disponível. Outros modelos e provedores não foram avaliados nesta etapa.

O modelo 4B apresentou maior taxa de acerto nas duas classificações, enquanto o modelo 2B teve menor tempo médio de resposta, mas apresentou maior dificuldade na identificação da urgência.

Essa comparação não representa uma avaliação geral dos modelos de linguagem disponíveis, mas um primeiro experimento dentro das condições de execução estabelecidas.

### Conclusão

Nos testes realizados, o Qwen 3.5 4B apresentou maior taxa de acerto tanto na identificação da categoria quanto na classificação da urgência.

O Qwen 3.5 2B apresentou menor tempo médio de execução, mas teve dificuldades em distinguir chamados de urgência média, classificando todos os casos desse grupo como baixa urgência.

Considerando os resultados obtidos, o modelo 4B foi escolhido como a opção principal para o classificador.

### Limitações da avaliação

- O conjunto de avaliação contém apenas 26 casos.
- Os casos foram elaborados pelo próprio autor e podem não representar toda a variedade de chamados reais.
- Alguns exemplos possuem termos semelhantes aos utilizados no prompt, o que pode favorecer o desempenho do modelo.
- Parte do gabarito foi revisada após observar as respostas do modelo, seguindo os critérios definidos no prompt.
- Cada modelo foi avaliado em uma única rodada.
- O tempo médio pode incluir o carregamento inicial do modelo.
- A comparação ficou restrita a dois modelos da mesma família.
- Os resultados representam o desempenho no conjunto atual de testes e não garantem a mesma taxa de acerto em situações reais.

## Status

Projeto em desenvolvimento incremental.

O classificador inicial está implementado e em fase de avaliação e aprimoramento.