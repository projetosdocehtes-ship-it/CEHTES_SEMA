"""Gera a comparação vertical dos casos de ilhamento com e sem corte prévio."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


BASE = Path(__file__).resolve().parent
RESULTADOS = BASE / "resultados"
SAIDA = BASE / "graficos" / "comparacao_cenario_06_corte_vs_07_sem_corte.png"

CASOS = [
    (
        "Cenário 6 — corte prévio de 7 kW",
        RESULTADOS / "transitorio_cenario_06.json",
        True,
    ),
    (
        "Cenário 7 — sem corte de carga",
        RESULTADOS / "transitorio_cenario_07_sem_corte.json",
        False,
    ),
]


def carregar(caminho: Path) -> dict:
    return json.loads(caminho.read_text(encoding="utf-8"))


def formatar_caso(ax_p, ax_v, titulo: str, caminho: Path, tem_corte: bool) -> None:
    resultado = carregar(caminho)
    serie = resultado["serie_temporal"]
    tempo = np.asarray(serie["tempo_s"], dtype=float)
    carga = np.asarray(serie["carga_kw"], dtype=float)
    pv = np.asarray(serie["pv_kw"], dtype=float)
    deficit = np.asarray(serie["deficit_kw"], dtype=float)
    corte = np.asarray(serie["carga_cortada_kw"], dtype=float)
    tensao = np.asarray(serie["tensao_pcc_pu"], dtype=float)
    frequencia = np.asarray(serie["frequencia_hz"], dtype=float)

    ax_p.axvspan(2.0, 6.0, color="#dceaf7", alpha=0.7, label="Período ilhado")
    ax_p.axvline(2.0, color="#355070", linestyle="--", linewidth=1.1)
    ax_p.plot(tempo, carga, color="#1f4e79", linewidth=2.1, label="Carga no barramento")
    ax_p.plot(tempo, pv, color="#d18b00", linewidth=2.0, label="Potência FV")
    ax_p.plot(tempo, deficit, color="#b42318", linestyle="--", linewidth=1.8, label="Déficit de potência")
    if tem_corte:
        ax_p.step(tempo, corte, where="post", color="#6b7280", linestyle=":", linewidth=1.7,
                  label="Carga cortada")
        ax_p.axvline(1.5, color="#6b7280", linestyle="-.", linewidth=1.0)
        ax_p.annotate(
            "Corte de 7 kW\na 1,5 s",
            xy=(1.5, 8.0), xytext=(0.38, 13.6),
            arrowprops={"arrowstyle": "->", "color": "#59636e"},
            fontsize=9, color="#374151",
        )
    else:
        ax_p.annotate(
            "Déficit máx.\n3,09 kW",
            xy=(3.1, 3.09), xytext=(3.45, 6.4),
            arrowprops={"arrowstyle": "->", "color": "#b42318"},
            fontsize=9, color="#9b1c13",
        )
    ax_p.set_title(titulo, loc="left", fontsize=12, fontweight="bold", color="#17365d")
    ax_p.set_ylabel("Potência (kW)")
    ax_p.set_xlim(0, 6)
    ax_p.set_ylim(0, 17)
    ax_p.grid(True, color="#d8dee8", linewidth=0.7)
    ax_p.legend(loc="upper right", ncol=2, fontsize=8, frameon=True)

    ax_v.axvspan(2.0, 6.0, color="#dceaf7", alpha=0.7)
    ax_v.axvline(2.0, color="#355070", linestyle="--", linewidth=1.1)
    ax_v.plot(tempo, tensao, color="#14866d", linewidth=2.0, label="Tensão PCC (pu)")
    ax_v.set_ylabel("Tensão (pu)", color="#14866d")
    ax_v.tick_params(axis="y", labelcolor="#14866d")
    ax_v.set_xlim(0, 6)
    ax_v.set_ylim(-0.04, 1.12)
    ax_v.grid(True, color="#d8dee8", linewidth=0.7)
    ax_f = ax_v.twinx()
    ax_f.plot(tempo, frequencia, color="#7a5195", linewidth=1.9, linestyle="-.", label="Frequência (Hz)")
    ax_f.set_ylabel("Frequência (Hz)", color="#7a5195")
    ax_f.tick_params(axis="y", labelcolor="#7a5195")
    ax_f.set_ylim(-2, 66)
    lines = [
        line for line in ax_v.get_lines() + ax_f.get_lines()
        if not line.get_label().startswith("_")
    ]
    ax_v.legend(lines, [line.get_label() for line in lines], loc="upper right", fontsize=8, frameon=True)
    if not tem_corte:
        ax_v.text(
            3.0, 0.54, "Tensão e frequência não se sustentam\nquando a FV não cobre os 15 kW",
            fontsize=9, color="#7a1d1d", ha="center", va="center",
            bbox={"boxstyle": "round,pad=0.35", "facecolor": "white", "edgecolor": "#c77"},
        )


def main() -> None:
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})
    fig, axes = plt.subplots(2, 2, figsize=(13.2, 8.2), sharex="col", constrained_layout=True)
    for row, (titulo, caminho, tem_corte) in enumerate(CASOS):
        formatar_caso(axes[row, 0], axes[row, 1], titulo, caminho, tem_corte)
        axes[row, 0].set_xlabel("Tempo (s)")
        axes[row, 1].set_xlabel("Tempo (s)")
    fig.suptitle(
        "Ilhamento FV — efeito do corte prévio de carga",
        fontsize=16, fontweight="bold", color="#17365d",
    )
    fig.savefig(SAIDA, dpi=180, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Gráfico gravado em: {SAIDA}")


if __name__ == "__main__":
    main()
