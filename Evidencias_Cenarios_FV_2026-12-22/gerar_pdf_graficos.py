"""Combina os gráficos entregues em um PDF paisagem, uma figura por página."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages


BASE = Path(__file__).resolve().parent
GRAFICOS = BASE / "graficos"
ARQUIVOS = [
    GRAFICOS / "transitorios_potencia_01_a_06.png",
    GRAFICOS / "transitorios_tensao_frequencia_01_a_06.png",
    GRAFICOS / "comparacao_cenario_06_corte_vs_07_sem_corte.png",
    GRAFICOS / "economia_janeiro_2026.png",
    GRAFICOS / "despacho_bess_primeiras_48h.png",
]
DESTINO = GRAFICOS / "relatorio_graficos_cenarios_fv.pdf"


def main() -> None:
    with PdfPages(DESTINO) as pdf:
        for caminho in ARQUIVOS:
            imagem = plt.imread(caminho)
            fig = plt.figure(figsize=(14, 7.875), facecolor="white")
            ax = fig.add_axes([0.025, 0.025, 0.95, 0.95])
            ax.imshow(imagem)
            ax.axis("off")
            pdf.savefig(fig, facecolor="white")
            plt.close(fig)
    print(f"PDF de gráficos atualizado: {DESTINO}")


if __name__ == "__main__":
    main()
