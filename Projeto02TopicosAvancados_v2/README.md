# Simulação do Projeto 02 — Computação Quântica / Simulação Numérica

Este repositório contém o script `simulacao_projeto02.py` para execução das etapas de simulação numérica, análise estatística, geração de gráficos com `matplotlib` e busca de Grover do **Projeto 02**, com parâmetros fixos configurados para reprodutibilidade exata.

## Requisitos

* **Python:** 3.9 ou superior
* **Bibliotecas:** `numpy` e `matplotlib`

Instalação das dependências:

```bash
pip install numpy matplotlib
```

## Execução

No terminal, dentro do diretório do projeto, execute:

```bash
python simulacao_projeto02.py
```

## Parâmetros Fixos Utilizados

* **Semente aleatória:** `SEMENTE = 20261214` (garante reprodutibilidade exata dos sorteios)
* **Tempo de espera:** $t = 16\;\mu\text{s}$ (`16e-6` s)
* **Amostras por fase (Etapa 3):** $N = 1.000$
* **Repetições para $\alpha = \pi/4$:** $R \in \{100, 10.000\}$
* **Execuções na busca de Grover (Etapa 5):** $R = 10.000$

## Gráficos Gerados (`graficos_projeto02/`)

Ao executar `simulacao_projeto02.py`, os seguintes gráficos são salvos automaticamente na pasta `graficos_projeto02/`:

* `etapa3_distribuicao_fases.png`: Histogramas e médias das amostras por fase ($N = 1.000$).
* `alpha_pi4_comparacao.png`: Comparação entre frequência empírica e probabilidade teórica para $\alpha = \pi/4$ ($R \in \{100, 10.000\}$).
* `etapa5_grover_sucesso.png`: Taxa de sucesso empírica vs. teórica na busca de Grover ($R = 10.000$).

## Estrutura do Repositório

```text
.
├── README.md
├── simulacao_projeto02.py
└── graficos_projeto02/
    ├── etapa3_distribuicao_fases.png
    ├── alpha_pi4_comparacao.png
    └── etapa5_grover_sucesso.png
```
