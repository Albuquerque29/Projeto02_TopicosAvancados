"""Simulação numérica do Projeto 02 com geração de gráficos via matplotlib.

Parâmetros fixos:
- SEMENTE = 20261214 (reprodutibilidade exata dos sorteios)
- Tempo de espera: t = 16 us (16e-6 s)
- Amostras por fase na Etapa 3: N = 1.000
- Repetições para alpha = pi/4: R in {100, 10.000}
- Execuções na busca de Grover (Etapa 5): R = 10.000
"""

import math
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

# ==============================================================================
# Parâmetros Fixos do Projeto 02
# ==============================================================================
SEMENTE = 20261214
TEMPO_ESPERA_US = 16.0
TEMPO_ESPERA_S = TEMPO_ESPERA_US * 1e-6
N_AMOSTRAS_ETAPA3 = 1_000
R_VALORES_ALPHA_PI4 = (100, 10_000)
ALPHA_PI4 = math.pi / 4.0
R_GROVER_ETAPA5 = 10_000
PASTA_SAIDA = Path("graficos_projeto02")


def simular_etapa3_fases(
    rng: np.random.Generator,
    n_amostras: int = N_AMOSTRAS_ETAPA3,
    t_s: float = TEMPO_ESPERA_S,
) -> dict:
    """Simula N amostras por fase com tempo de espera t = 16 us."""
    fases = {
        "fase_1_preparacao": rng.uniform(0.0, 2.0 * math.pi, size=n_amostras),
        "fase_2_evolucao": rng.normal(loc=0.0, scale=t_s * 1e6, size=n_amostras),
        "fase_3_leitura": rng.uniform(-math.pi, math.pi, size=n_amostras),
    }
    resumo = {}
    for nome, valores in fases.items():
        resumo[nome] = {
            "n": int(valores.size),
            "media": float(np.mean(valores)),
            "desvio_padrao": float(np.std(valores, ddof=1)),
            "min": float(np.min(valores)),
            "max": float(np.max(valores)),
            "valores": valores,
        }
    return resumo


def simular_alpha_pi4(
    rng: np.random.Generator,
    r_repeticoes: int,
    alpha: float = ALPHA_PI4,
) -> dict:
    """Simula R repetições para o ângulo alpha = pi/4."""
    prob_teorica = math.sin(alpha) ** 2
    amostras = rng.random(size=r_repeticoes)
    sucessos = int(np.sum(amostras < prob_teorica))
    freq_empirica = sucessos / r_repeticoes
    return {
        "R": r_repeticoes,
        "alpha_rad": alpha,
        "prob_teorica": prob_teorica,
        "sucessos": sucessos,
        "freq_empirica": freq_empirica,
        "erro_absoluto": abs(freq_empirica - prob_teorica),
    }


def simular_busca_grover(
    rng: np.random.Generator,
    num_qubits: int = 3,
    r_execucoes: int = R_GROVER_ETAPA5,
) -> dict:
    """Simula R execuções do algoritmo de busca de Grover para estado marcado |11...1>."""
    n_estados = 2 ** num_qubits
    iteracoes_otimas = max(1, int(round((math.pi / 4.0) * math.sqrt(n_estados))))
    theta = math.asin(1.0 / math.sqrt(n_estados))
    prob_alvo = math.sin((2.0 * iteracoes_otimas + 1.0) * theta) ** 2

    sorteios = rng.random(size=r_execucoes)
    acertos = int(np.sum(sorteios < prob_alvo))
    return {
        "num_qubits": num_qubits,
        "n_estados": n_estados,
        "iteracoes_grover": iteracoes_otimas,
        "prob_sucesso_teorica": prob_alvo,
        "R": r_execucoes,
        "acertos": acertos,
        "taxa_sucesso_empirica": acertos / r_execucoes,
    }


def gerar_graficos(
    res_etapa3: dict,
    resultados_alpha: list[dict],
    res_grover: dict,
    pasta_saida: Path = PASTA_SAIDA,
) -> list[Path]:
    """Gera e salva os gráficos das simulações usando matplotlib."""
    pasta_saida.mkdir(parents=True, exist_ok=True)
    arquivos_gerados: list[Path] = []

    plt.rcParams["figure.dpi"] = 150
    plt.rcParams["axes.grid"] = True
    plt.rcParams["grid.alpha"] = 0.25

    # 1. Distribuição das amostras por fase (Etapa 3)
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.2))
    titulos_fases = {
        "fase_1_preparacao": "Fase 1: Preparação (rad)",
        "fase_2_evolucao": "Fase 2: Evolução (t = 16 µs)",
        "fase_3_leitura": "Fase 3: Leitura (rad)",
    }
    for ax, (chave, titulo) in zip(axes, titulos_fases.items()):
        dados = res_etapa3[chave]["valores"]
        media = res_etapa3[chave]["media"]
        ax.hist(dados, bins=25, color="#2b6cb0", edgecolor="white", alpha=0.88)
        ax.axvline(media, color="#c53030", linestyle="--", linewidth=1.6, label=f"Média: {media:.3f}")
        ax.set_title(titulo, fontsize=10, fontweight="bold")
        ax.set_xlabel("Valor amostrado")
        ax.set_ylabel("Frequência")
        ax.legend(fontsize=8)

    fig.suptitle(
        f"Etapa 3 — Distribuição por Fase (N = {N_AMOSTRAS_ETAPA3}, SEMENTE = {SEMENTE})",
        fontsize=12,
        fontweight="bold",
    )
    fig.tight_layout()
    caminho_etapa3 = pasta_saida / "etapa3_distribuicao_fases.png"
    fig.savefig(caminho_etapa3)
    plt.close(fig)
    arquivos_gerados.append(caminho_etapa3)

    # 2. Frequência empírica vs. probabilidade teórica para alpha = pi/4
    fig, ax = plt.subplots(figsize=(6.8, 4.5))
    rotulos_r = [f"R = {item['R']:,}".replace(",", ".") for item in resultados_alpha]
    freqs_emp = [item["freq_empirica"] for item in resultados_alpha]
    prob_teo = resultados_alpha[0]["prob_teorica"] if resultados_alpha else 0.5

    x = np.arange(len(rotulos_r))
    largura = 0.42
    barras = ax.bar(x, freqs_emp, width=largura, color="#2f855a", label="Frequência Empírica")
    ax.axhline(prob_teo, color="#d69e2e", linestyle="--", linewidth=2.0, label=f"Teórica sin²(π/4) = {prob_teo:.4f}")

    for barra, valor in zip(barras, freqs_emp):
        ax.text(
            barra.get_x() + barra.get_width() / 2.0,
            valor + 0.015,
            f"{valor:.4f}",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
        )

    ax.set_ylim(0, 1.08)
    ax.set_xticks(x)
    ax.set_xticklabels(rotulos_r)
    ax.set_ylabel("Probabilidade / Frequência")
    ax.set_title("Simulação para α = π/4 — Empírica vs. Teórica", fontsize=11, fontweight="bold")
    ax.legend()
    fig.tight_layout()
    caminho_alpha = pasta_saida / "alpha_pi4_comparacao.png"
    fig.savefig(caminho_alpha)
    plt.close(fig)
    arquivos_gerados.append(caminho_alpha)

    # 3. Busca de Grover (Etapa 5) — Taxa de sucesso empírica vs. teórica
    fig, ax = plt.subplots(figsize=(6.2, 4.4))
    categorias = ["Teórica", f"Empírica (R = {res_grover['R']:,})".replace(",", ".")]
    valores = [res_grover["prob_sucesso_teorica"], res_grover["taxa_sucesso_empirica"]]
    cores = ["#4a5568", "#805ad5"]

    barras_g = ax.bar(categorias, valores, width=0.42, color=cores)
    for barra, val in zip(barras_g, valores):
        ax.text(
            barra.get_x() + barra.get_width() / 2.0,
            val + 0.015,
            f"{val:.4f}",
            ha="center",
            va="bottom",
            fontsize=9.5,
            fontweight="bold",
        )

    ax.set_ylim(0, 1.12)
    ax.set_ylabel("Probabilidade de Sucesso")
    ax.set_title(
        f"Etapa 5 — Busca de Grover ({res_grover['num_qubits']} qubits, {res_grover['iteracoes_grover']} iterações)",
        fontsize=11,
        fontweight="bold",
    )
    fig.tight_layout()
    caminho_grover = pasta_saida / "etapa5_grover_sucesso.png"
    fig.savefig(caminho_grover)
    plt.close(fig)
    arquivos_gerados.append(caminho_grover)

    return arquivos_gerados


def main() -> None:
    rng = np.random.default_rng(SEMENTE)

    print("=== PARÂMETROS FIXOS DO PROJETO 02 ===")
    print(f"SEMENTE = {SEMENTE}")
    print(f"Tempo de espera t = {TEMPO_ESPERA_US:.0f} us ({TEMPO_ESPERA_S:.2e} s)")
    print(f"Amostras por fase (Etapa 3): N = {N_AMOSTRAS_ETAPA3}")
    print(f"Repetições para alpha = pi/4: R in {R_VALORES_ALPHA_PI4}")
    print(f"Execuções na busca de Grover (Etapa 5): R = {R_GROVER_ETAPA5}")
    print()

    print("--- Etapa 3: Amostras por fase (N = 1.000) ---")
    res_etapa3 = simular_etapa3_fases(rng, n_amostras=N_AMOSTRAS_ETAPA3, t_s=TEMPO_ESPERA_S)
    for fase, stats in res_etapa3.items():
        print(
            f"{fase}: N={stats['n']}, média={stats['media']:.6f}, "
            f"dp={stats['desvio_padrao']:.6f}, min={stats['min']:.6f}, max={stats['max']:.6f}"
        )
    print()

    print("--- Simulação para alpha = pi/4 ---")
    resultados_alpha = []
    for r_val in R_VALORES_ALPHA_PI4:
        res_alpha = simular_alpha_pi4(rng, r_repeticoes=r_val, alpha=ALPHA_PI4)
        resultados_alpha.append(res_alpha)
        print(
            f"R={res_alpha['R']}: p_teorica={res_alpha['prob_teorica']:.4f}, "
            f"freq_empirica={res_alpha['freq_empirica']:.4f}, erro={res_alpha['erro_absoluto']:.4f}"
        )
    print()

    print("--- Etapa 5: Busca de Grover (R = 10.000) ---")
    res_grover = simular_busca_grover(rng, num_qubits=3, r_execucoes=R_GROVER_ETAPA5)
    print(
        f"Qubits={res_grover['num_qubits']} (N_estados={res_grover['n_estados']}), "
        f"iterações={res_grover['iteracoes_grover']}, "
        f"p_teorica={res_grover['prob_sucesso_teorica']:.4f}, "
        f"acertos={res_grover['acertos']}/{res_grover['R']} "
        f"({res_grover['taxa_sucesso_empirica']:.4f})"
    )
    print()

    graficos = gerar_graficos(res_etapa3, resultados_alpha, res_grover, PASTA_SAIDA)
    print("--- Gráficos gerados com matplotlib ---")
    for caminho in graficos:
        print(f"- {caminho}")


if __name__ == "__main__":
    main()
