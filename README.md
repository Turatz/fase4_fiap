# SIGIC — Sistema Inteligente de Gerenciamento da Infraestrutura da Colônia

Projeto da **Fase 4** da Missão **Aurora Siger** (FIAP): um sistema em Python que representa a infraestrutura da colônia como uma **rede (grafo)** e gerencia a **energia** de cada módulo, com menu interativo no terminal.

Os dados são hipotéticos e servem como parâmetros da simulação.

## Equipe

- Clara Mei
- Daniel Turatti
- Vinicius Ramos
- Gustavo Mathias

## O que o sistema faz

- **Rede energética:** 7 vértices (armazenamento de energia, habitação, agricultura, laboratório, comunicação, suporte médico e produção de oxigênio) ligados por 10 conexões com distância em km. O grafo é **não direcionado e ponderado**.
- **Algoritmos de rede:** busca em largura (BFS), busca em profundidade (DFS), menor caminho (Dijkstra) e identificação de conexões críticas.
- **Módulos da colônia:** cada módulo tem consumo energético, prioridade operacional (1 a 5), necessidade de comunicação, capacidade de armazenamento e status (`ativo` ou `inativo`). Os dados podem ser editados pelo menu.
- **Energia:** geração solar e eólica, armazenamento principal e reserva, e um ciclo de energia que calcula produção, consumo, energia não atendida e energia descartada.
- **Modos de operação:** `normal`, `econômico` e `emergência`, escolhidos automaticamente pela energia armazenada (com histerese para não oscilar) ou ativados manualmente. Na emergência só funcionam os sistemas essenciais.

## Estrutura do projeto

```
.
├── codigo_fonte.py            # arquivo principal (executa o sistema)
├── arquivos_auxiliares/
│   ├── rede/                  # grafo, algoritmos (BFS, DFS, Dijkstra) e gerenciador da rede
│   ├── modulos/               # módulos da colônia e modos de operação
│   ├── energia/               # armazenamento de energia (principal e reserva)
│   ├── geradores/             # geração solar e eólica
│   ├── menus/                 # menus do terminal
│   └── sistema_central/       # classe SIGIC, que integra tudo
├── testes/                    # scripts de teste de cada parte do sistema
├── rede_colonia.pdf           # diagrama e análise da rede da colônia
├── documentacao_complementar.pdf
└── link_video.txt             # link do vídeo de demonstração
```

## Como executar

Requisito: **Python 3.10 ou superior** (o código usa `match/case`). Não é preciso instalar nenhuma biblioteca, pois o projeto usa só a biblioteca padrão (`collections.deque`, `heapq` e `random`).

```bash
git clone https://github.com/Turatz/fase4_fiap.git
cd fase4_fiap
python codigo_fonte.py
```

No Linux ou macOS, use `python3` no lugar de `python`.

## Menu principal

```
===== SIGIC =====
1. Gerenciar módulos
2. Consultar infraestrutura
3. Gerenciar energia
4. Visualizar rede energética
5. Gerenciar modos de operação
0. Sair
```

| Opção | O que faz |
|---|---|
| 1. Gerenciar módulos | Edita consumo, prioridade, comunicação e capacidade de um módulo, ou lista os módulos. |
| 2. Consultar infraestrutura | Mostra os dados e o status de todos os módulos. |
| 3. Gerenciar energia | Executa um ciclo de energia e mostra o relatório (produção, consumo, reservas, energia descartada). |
| 4. Visualizar rede energética | Abre o submenu da rede (veja abaixo). |
| 5. Gerenciar modos de operação | Mostra o modo atual e permite ativar normal, econômico, emergência ou voltar ao automático. |

### Submenu da rede

```
===== REDE ENERGÉTICA =====
1. Consultar lista de adjacência
2. Consultar matriz de adjacência
3. Busca em largura (BFS)
4. Busca em profundidade (DFS)
5. Encontrar menor caminho (Dijkstra)
6. Identificar conexões críticas
0. Voltar
```

Exemplo de uso: na opção 5, informe `armazenamento` como origem e `suporte_medico` como destino. O resultado é o caminho `armazenamento → producao_oxigenio → suporte_medico`, com **12 km**.

Os identificadores dos módulos são: `armazenamento`, `habitacao`, `agricultura`, `laboratorio`, `comunicacao`, `suporte_medico` e `producao_oxigenio`.

## Estruturas de dados utilizadas

| Estrutura | Onde é usada |
|---|---|
| Dicionário de dicionários | Lista de adjacência do grafo |
| Lista de listas | Matriz de adjacência |
| Fila (`deque`) | Busca em largura (BFS) |
| Pilha (lista) | Busca em profundidade (DFS) |
| Fila de prioridade (`heapq`) | Dijkstra |
| Tuplas e dicionários | Conexões, módulos e resultados dos ciclos |

## Modelagem matemática e sustentabilidade (ESG)

- **Consumo por modo:** `C(m) = Σ cᵢ · (1 − rₘ)`, onde `cᵢ` é o consumo de cada módulo ativo e `rₘ` é a redução do modo (normal 0%, econômico 20%, emergência 50%).
- **Otimização:** como `dC/dr = −C₀`, cada ponto percentual de redução poupa 3,7 kWh por ciclo (com C₀ = 370 kWh).
- **Geração:** cada gerador (solar e eólico) produz `5 · x` kWh, com `x` de 1 a 100.
- **ESG:** priorização dos sistemas críticos (oxigênio, habitação, agricultura e suporte médico), uso eficiente da energia, reserva para emergências e redução do desperdício.

Os detalhes estão em `documentacao_complementar.pdf`.

## Testes

Os scripts da pasta `testes/` testam cada parte do sistema. Para rodar um deles, a partir da raiz do projeto:

```bash
python -m testes.teste_grafo
python -m testes.teste_algoritmos
python -m testes.teste_conexoes_criticas
python -m testes.teste_ciclos
```

Os demais seguem o mesmo padrão (`teste_armazenamento`, `teste_consumo`, `teste_energia`, `teste_gerenciadorrede`, `teste_integracao_energetica` e `teste_modos`).

## Entrega

- **Código-fonte:** `codigo_fonte.py` e a pasta `arquivos_auxiliares/`
- **Rede da colônia:** `rede_colonia.pdf`
- **Documentação complementar:** `documentacao_complementar.pdf`
- **Vídeo de demonstração:** https://youtu.be/L8bLG8Ctz3Q (também em `link_video.txt`)
