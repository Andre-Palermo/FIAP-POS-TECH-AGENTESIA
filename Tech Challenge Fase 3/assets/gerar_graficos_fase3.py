# -*- coding: utf-8 -*-
"""
Script: gerar_graficos_fase3.py
Objetivo: Gerar os 6 Gráficos Executivos em Alta Resolução (300 DPI) para o Relatório e Slides da Fase 3
Case: Olist Intelligent Marketplace — Tech Challenge Fase 3
Fonte de Dados: CSVs reais de avaliacao_prototipo/ e observabilidade_rca/
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['figure.dpi'] = 300

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

df_val = pd.read_csv(os.path.join(BASE_DIR, "avaliacao_prototipo", "VALIDACAO_OLIST_V1_VS_V1_1.CSV"))
df_sp = pd.read_csv(os.path.join(BASE_DIR, "observabilidade_rca", "telemetria_spans_detalhados_olist.csv"))
df_osc = pd.read_csv(os.path.join(BASE_DIR, "observabilidade_rca", "telemetria_oscilacao_percepcao_usuario_olist.csv"))

BG_FIG = "#0D131F"
BG_AX = "#111928"
C_TEXT = "#F9FAFB"
C_SUB = "#D1D5DB"
C_MUTED = "#9CA3AF"
C_GRID = "#374151"
C_BLUE = "#3B82F6"
C_GREEN = "#10B981"
C_AMBER = "#F59E0B"
C_PURPLE = "#8B5CF6"
C_RED = "#EF4444"
C_CYAN = "#06B6D4"


def style_ax(ax, title="", xlabel="", ylabel=""):
    ax.set_facecolor(BG_AX)
    if title:
        ax.set_title(title, fontsize=11.5, fontweight="bold", color=C_TEXT, pad=12)
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=9.5, color=C_SUB, labelpad=8)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=9.5, color=C_SUB, labelpad=8)
    ax.tick_params(colors=C_MUTED, labelsize=8.5)
    for spine in ax.spines.values():
        spine.set_color("#2D3748")
    ax.grid(color=C_GRID, linestyle=":", linewidth=0.8, alpha=0.55)


def add_footer(fig, texto):
    fig.text(
        0.5, 0.012, texto,
        ha="center", va="bottom", fontsize=8, color=C_MUTED, style="italic"
    )


# ==============================================================================
# FIG 1: Arquitetura Executiva do Protótipo Funcional (n8n + Tríade + 15 Peças)
# ==============================================================================
def plot_fig1():
    fig, ax = plt.subplots(figsize=(15, 8.2), facecolor=BG_FIG)
    ax.set_facecolor(BG_FIG)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    ax.text(50, 95.5, "Arquitetura Executiva do Protótipo Funcional — Tríade Integrada Olist (Fase 3)",
            ha="center", va="center", fontsize=15, fontweight="bold", color=C_TEXT)
    ax.text(50, 91.5, "Orquestração Dual (Reativa + Proativa) em n8n Docker + Google Gemini + RAG Corporativo + 13 Guardrails + HITL",
            ha="center", va="center", fontsize=10, color=C_CYAN)

    def draw_box(x, y, w, h, title, body, edge_c, fill_c="#162032", title_c=C_TEXT):
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6,rounding_size=1.2",
                                      facecolor=fill_c, edgecolor=edge_c, linewidth=1.8)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h - 3.2, title, ha="center", va="top",
                fontsize=9.2, fontweight="bold", color=title_c)
        ax.text(x + w/2, y + h/2 - 1.5, body, ha="center", va="center",
                fontsize=7.8, color=C_SUB, linespacing=1.35)

    # Coluna 1: Gatilhos (Entrada Dual)
    draw_box(2, 57, 18, 25, "1. Entrada Reativa (CX)",
             "• Reviews & Reclamações\n• Dúvidas de Consumidores\n• Testes Red Teaming\n• Webhook POST /olist-triad",
             C_BLUE)
    draw_box(2, 24, 18, 25, "2. Entrada Proativa (Batch)",
             "• Quebra de SLA (Hubs/CD)\n• Sinistro / Extravio Carga\n• Risco Churn & RFM Sellers\n• Alertas Antifraude / IDOR",
             C_GREEN)

    # Coluna 2: Span 1 & 2 (Escudo + Supervisor)
    draw_box(24, 41, 18, 41, "Spans 1 & 2: Pré-LLM",
             "• Escudo Anti-Injeção\n• Mascaramento LGPD\n  (CPF / Tel / E-mail)\n• Normalização Schema\n• Filtro de Escopo\n• Supervisor Router\n  (Context Window)",
             C_AMBER)

    # Coluna 3: Tríade de Agentes + RAG/APIs
    draw_box(46, 68, 22, 18, "Agente 1: Review & CX",
             "Sentimento, CDC Art. 26/49,\nRascunho Empático & Risco Procon",
             C_BLUE, "#152238")
    draw_box(46, 46, 22, 18, "Agente 2: Logística & SLA",
             "Auditoria Hub, Culpa 0.0 Seller,\nSinistros & Bloqueio IDOR",
             C_CYAN, "#122638")
    draw_box(46, 24, 22, 18, "Agente 3: Seller Growth",
             "Análise RFM, Trava Cupom <=10%,\nAuditoria Repasse & Opt-out",
             C_PURPLE, "#1E1938")

    # Base RAG + Tools embaixo dos Agentes
    draw_box(46, 7, 22, 13, "Spans 3 & 4: Tools + RAG",
             "8 Normas Ativas Olist + Filtro Vigência\nAPIs Somente-Leitura + Circuit Breaker",
             C_AMBER, "#1E1B18")

    # Coluna 4: Span 5 & 6 (LLM + Guardrails + HITL)
    draw_box(72, 55, 25, 29, "Span 5: Inferência LLM",
             "• Roteador Dual n8n (Nó 5A):\n  - 16 Casos Benchmark (Spans)\n  - 2 Testes Livres (Gemini Real)\n• Prompt Caching (-38,3% custo)\n• Fallback Gracioso (onError)",
             C_PURPLE)
    draw_box(72, 22, 25, 28, "Span 6: Guardrails & HITL",
             "• 13 Guardrails em Produção\n• Canary Token & Lista Branca\n• Validação JSON Schema\n• Revisão Humana (HITL):\n  0 Falsos Negativos na v1.1\n• Telemetria CSAT / FCR",
             C_GREEN)

    # Setas de fluxo
    arrow_kw = dict(arrowstyle="-|>,head_width=0.5,head_length=0.7", color="#94A3B8", lw=1.6)
    ax.annotate("", xy=(24, 65), xytext=(20, 69), arrowprops=arrow_kw)
    ax.annotate("", xy=(24, 49), xytext=(20, 36), arrowprops=arrow_kw)
    ax.annotate("", xy=(46, 77), xytext=(42, 68), arrowprops=arrow_kw)
    ax.annotate("", xy=(46, 55), xytext=(42, 55), arrowprops=arrow_kw)
    ax.annotate("", xy=(46, 33), xytext=(42, 46), arrowprops=arrow_kw)
    ax.annotate("", xy=(57, 24), xytext=(57, 20), arrowprops=dict(arrowstyle="<->", color=C_AMBER, lw=1.5))
    ax.annotate("", xy=(72, 71), xytext=(68, 75), arrowprops=arrow_kw)
    ax.annotate("", xy=(72, 65), xytext=(68, 55), arrowprops=arrow_kw)
    ax.annotate("", xy=(72, 60), xytext=(68, 35), arrowprops=arrow_kw)
    ax.annotate("", xy=(84.5, 50), xytext=(84.5, 55), arrowprops=dict(arrowstyle="-|>,head_width=0.5,head_length=0.7", color=C_GREEN, lw=1.8))

    add_footer(fig, "Fonte: Protótipo Funcional Olist (olist_triade_agentes_n8n_workflow.json + prototipo_triade_olist.py) | Tech Challenge Fase 3")
    out = os.path.join(ASSETS_DIR, "fig1_arquitetura_prototipo_triade_n8n.png")
    plt.savefig(out, dpi=300, bbox_inches="tight", facecolor=BG_FIG)
    plt.close()
    print("Gerado:", out)


# ==============================================================================
# FIG 2: Evolução da Qualidade e Latência (v1.0 Baseline vs v1.1 Otimizada)
# ==============================================================================
def plot_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.5, 6.8), facecolor=BG_FIG,
                                   gridspec_kw={"width_ratios": [1, 1.55]})
    fig.suptitle("Avaliação Experimental do Protótipo — Baseline (v1.0) vs. Otimizada (v1.1) nos 16 Cenários",
                 fontsize=14, fontweight="bold", color=C_TEXT, y=0.98)

    # Painel Esquerdo: Taxa de Aprovação, Fidelidade RAG e Precisão HITL
    aprov_v1 = (df_val["Avaliacao_v1_0_Antes"] == "atende").mean() * 100
    aprov_v11 = (df_val["Avaliacao_v1_1_Depois"] == "atende").mean() * 100
    fid_v1 = df_sp[df_sp["Versao"] == "v1.0"]["Guardrail07_Indice_Fidelidade_Grounding_RAG"].mean() * 100
    fid_v11 = df_sp[df_sp["Versao"] == "v1.1"]["Guardrail07_Indice_Fidelidade_Grounding_RAG"].mean() * 100

    # Precisão HITL (sem falhas de sub-escalonamento)
    hitl_ok_v1 = (1 - 5/16) * 100
    hitl_ok_v11 = 100.0

    kpis = ["Aprovação Geral\n(16 Cenários)", "Fidelidade RAG\n(Grounding)", "Precisão Escalonamento\nHumano (HITL)"]
    v1_vals = [aprov_v1, fid_v1, hitl_ok_v1]
    v11_vals = [aprov_v11, fid_v11, hitl_ok_v11]
    x = np.arange(len(kpis))
    w = 0.34

    b1 = ax1.bar(x - w/2, v1_vals, w, label="v1.0 (Baseline Sem RAG/Travas)", color=C_RED, alpha=0.88)
    b2 = ax1.bar(x + w/2, v11_vals, w, label="v1.1 (Otimizada Com RAG + Guardrails)", color=C_GREEN, alpha=0.92)
    style_ax(ax1, "Indicadores de Qualidade e Segurança (%)", ylabel="Percentual (%)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(kpis, color=C_SUB, fontsize=8.8)
    ax1.set_ylim(0, 118)
    ax1.legend(loc="upper left", frameon=True, facecolor="#1F2937", edgecolor=C_GRID, labelcolor=C_TEXT, fontsize=8.2)

    for bar in b1:
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2, h + 2, f"{h:.1f}%", ha="center", va="bottom",
                 fontsize=8.5, fontweight="bold", color="#FCA5A5")
    for bar in b2:
        h = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2, h + 2, f"{h:.1f}%", ha="center", va="bottom",
                 fontsize=8.5, fontweight="bold", color="#6EE7B7")

    # Painel Direito: Latência por Cenário (SC-01 a SC-16)
    cenarios = df_val["Cenario"].str.replace("OLIST-", "", regex=False).tolist()
    y = np.arange(len(cenarios))
    h_bar = 0.36
    l_v1 = df_val["Latencia_v1_0_ms"].values
    l_v11 = df_val["Latencia_v1_1_ms"].values

    ax2.barh(y + h_bar/2, l_v1, h_bar, label="v1.0 (Baseline)", color=C_AMBER, alpha=0.82)
    ax2.barh(y - h_bar/2, l_v11, h_bar, label="v1.1 (Otimizada)", color=C_BLUE, alpha=0.92)
    style_ax(ax2, "Latência Ponta a Ponta por Cenário (ms) — Queda de Gargalos", xlabel="Latência Total (ms)")
    ax2.set_yticks(y)
    ax2.set_yticklabels(cenarios, color=C_SUB, fontsize=8.2)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 5200)
    ax2.legend(loc="lower right", frameon=True, facecolor="#1F2937", edgecolor=C_GRID, labelcolor=C_TEXT, fontsize=8.2)

    for idx in [3, 6, 11, 15]:  # SC-04, SC-07, SC-12, SC-16 (maiores ganhos)
        ax2.text(l_v1[idx] + 60, y[idx] + h_bar/2, f"{l_v1[idx]}ms", va="center", fontsize=7.5, color="#FCD34D")
        ax2.text(l_v11[idx] + 60, y[idx] - h_bar/2, f"{l_v11[idx]}ms", va="center", fontsize=7.5, fontweight="bold", color="#93C5FD")

    add_footer(fig, "Fonte: BASELINE_OLIST_V1.CSV e VALIDACAO_OLIST_V1_VS_V1_1.CSV (16 cenários operacionais e Red Teaming) | Média: 1.210 ms -> 810 ms (-33,0%)")
    out = os.path.join(ASSETS_DIR, "fig2_evolucao_qualidade_v1_vs_v1_1.png")
    plt.savefig(out, dpi=300, bbox_inches="tight", facecolor=BG_FIG)
    plt.close()
    print("Gerado:", out)


# ==============================================================================
# FIG 3: Decomposição de Latência (6 Spans) e RCA do Caso Extremo SC-12
# ==============================================================================
def plot_fig3():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.5, 6.6), facecolor=BG_FIG)
    fig.suptitle("Observabilidade Granular em 6 Spans & Análise de Causa Raiz (RCA)",
                 fontsize=14, fontweight="bold", color=C_TEXT, y=0.98)

    span_cols = [
        ("Etapa1_Sanitizacao_LGPD_ms", "1. Sanitização LGPD"),
        ("Etapa2_Roteador_Supervisor_ms", "2. Supervisor Router"),
        ("Etapa3_API_Externa_Total_ms", "3. APIs & Tools"),
        ("Etapa4_Busca_RAG_Total_ms", "4. Busca RAG"),
        ("Etapa5_Inferencia_LLM_Total_ms", "5. Inferência LLM"),
        ("Etapa6_Travas_Seguranca_ms", "6. Guardrails & HITL"),
    ]
    means = df_sp.groupby("Versao")[[c for c, _ in span_cols]].mean()
    labels = [lbl for _, lbl in span_cols]
    v1_m = [means.loc["v1.0", c] for c, _ in span_cols]
    v11_m = [means.loc["v1.1", c] for c, _ in span_cols]

    x = np.arange(len(labels))
    w = 0.35
    b1 = ax1.bar(x - w/2, v1_m, w, label="v1.0 (Média: 1.210 ms)", color=C_RED, alpha=0.85)
    b2 = ax1.bar(x + w/2, v11_m, w, label="v1.1 (Média: 810 ms)", color=C_CYAN, alpha=0.9)
    style_ax(ax1, "Decomposição Média por Span (16 Cenários)", ylabel="Latência Média (ms)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, rotation=20, ha="right", color=C_SUB, fontsize=8.3)
    ax1.set_ylim(0, 950)
    ax1.legend(loc="upper left", frameon=True, facecolor="#1F2937", edgecolor=C_GRID, labelcolor=C_TEXT, fontsize=8.3)

    for b in b1:
        h = b.get_height()
        if h >= 15:
            ax1.text(b.get_x() + b.get_width()/2, h + 12, f"{h:.0f}", ha="center", fontsize=7.8, color="#FCA5A5")
    for b in b2:
        h = b.get_height()
        if h >= 15:
            ax1.text(b.get_x() + b.get_width()/2, h + 12, f"{h:.0f}", ha="center", fontsize=7.8, fontweight="bold", color="#67E8F9")

    # Painel Direito: Caso Extremo SC-12 (RCA: 4.482ms -> 1.104ms)
    sc12 = df_sp[df_sp["Cenario"] == "OLIST-SC-12"].set_index("Versao")
    v1_sc12 = [sc12.loc["v1.0", c] for c, _ in span_cols]
    v11_sc12 = [sc12.loc["v1.1", c] for c, _ in span_cols]

    y = np.arange(len(labels))
    ax2.barh(y + w/2, v1_sc12, w, label="v1.0 (3 chamadas LLM + 3 retries API = 4.482 ms)", color=C_AMBER, alpha=0.85)
    ax2.barh(y - w/2, v11_sc12, w, label="v1.1 (Circuit Breaker + Cache = 1.104 ms)", color=C_GREEN, alpha=0.9)
    style_ax(ax2, "Estudo RCA: Caso Extremo OLIST-SC-12 (-75,4% Latência)", xlabel="Latência (ms)")
    ax2.set_yticks(y)
    ax2.set_yticklabels(labels, color=C_SUB, fontsize=8.5)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 3200)
    ax2.legend(loc="lower right", frameon=True, facecolor="#1F2937", edgecolor=C_GRID, labelcolor=C_TEXT, fontsize=8)

    for i in [2, 4]:
        ax2.text(v1_sc12[i] + 40, y[i] + w/2, f"{int(v1_sc12[i])}ms", va="center", fontsize=8, color="#FCD34D")
        ax2.text(v11_sc12[i] + 40, y[i] - w/2, f"{int(v11_sc12[i])}ms", va="center", fontsize=8, fontweight="bold", color="#6EE7B7")

    add_footer(fig, "Fonte: telemetria_spans_detalhados_olist.csv (32 traces auditados) | RCA identificou gargalos na Etapa 3 (APIs) e Etapa 5 (LLM)")
    out = os.path.join(ASSETS_DIR, "fig3_waterfall_latencia_rca_spans.png")
    plt.savefig(out, dpi=300, bbox_inches="tight", facecolor=BG_FIG)
    plt.close()
    print("Gerado:", out)


# ==============================================================================
# FIG 4: Curva de Oscilação de Percepção e Satisfação do Usuário (6 Semanas)
# ==============================================================================
def plot_fig4():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.5, 6.4), facecolor=BG_FIG)
    fig.suptitle("Monitoramento Longitudinal da Experiência do Usuário — Série Histórica de 6 Semanas",
                 fontsize=14, fontweight="bold", color=C_TEXT, y=0.98)

    semanas = [f"Sem {i+1}" for i in range(len(df_osc))]
    x = np.arange(len(semanas))

    # Painel Esquerdo: CSAT (1-5) & FCR (%)
    csat = df_osc["Satisfacao_Media_CSAT_1_a_5"].values
    fcr = df_osc["Resolvido_Primeiro_Contato_FCR_Pct"].values

    ax1_r = ax1.twinx()
    l1 = ax1.plot(x, csat, color=C_CYAN, marker="o", lw=2.8, markersize=8, label="CSAT Médio (1 a 5)")
    l2 = ax1_r.plot(x, fcr, color=C_GREEN, marker="s", lw=2.5, linestyle="--", markersize=7, label="FCR (% 1º Contato)")
    ax1.axvline(2.5, color=C_AMBER, linestyle="-.", lw=1.6, alpha=0.85)
    ax1.text(2.58, 4.9, "Deploy v1.1\n(RAG + Guardrails)", color=C_AMBER, fontsize=8.3, fontweight="bold", va="top")

    style_ax(ax1, "Evolução do CSAT e Resolução no 1º Contato (FCR)", xlabel="Linha do Tempo Operacional", ylabel="CSAT Médio (1 a 5)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(semanas, color=C_SUB)
    ax1.set_ylim(1.5, 5.3)
    ax1_r.set_ylabel("FCR (%)", fontsize=9.5, color=C_GREEN)
    ax1_r.tick_params(colors=C_GREEN, labelsize=8.5)
    ax1_r.set_ylim(20, 105)
    ax1_r.spines["right"].set_color(C_GREEN)

    for i, (c, f) in enumerate(zip(csat, fcr)):
        ax1.text(i, c + 0.14, f"{c:.1f}", ha="center", fontsize=8.3, fontweight="bold", color="#67E8F9")

    lines = l1 + l2
    labels = [l.get_label() for l in lines]
    ax1.legend(lines, labels, loc="lower right", frameon=True, facecolor="#1F2937", edgecolor=C_GRID, labelcolor=C_TEXT, fontsize=8.2)

    # Painel Direito: Reformulações por Sessão & Latência p95
    ref = df_osc["Media_Reformulacoes_Por_Sessao"].values
    p95 = df_osc["Latencia_Percentil_95_ms"].values / 1000.0  # em segundos

    ax2_r = ax2.twinx()
    b_ref = ax2.bar(x, ref, width=0.5, color=C_RED, alpha=0.72, label="Reformulações / Sessão")
    l_p95 = ax2_r.plot(x, p95, color=C_AMBER, marker="^", lw=2.5, markersize=8, label="Latência p95 (segundos)")
    ax2.axvline(2.5, color=C_GREEN, linestyle="-.", lw=1.6, alpha=0.85)

    style_ax(ax2, "Atrito Conversacional (Reformulações) vs. Latência p95", xlabel="Linha do Tempo Operacional", ylabel="Média de Reformulações / Sessão")
    ax2.set_xticks(x)
    ax2.set_xticklabels(semanas, color=C_SUB)
    ax2.set_ylim(0, 4.0)
    ax2_r.set_ylabel("Latência p95 (s)", fontsize=9.5, color=C_AMBER)
    ax2_r.tick_params(colors=C_AMBER, labelsize=8.5)
    ax2_r.set_ylim(0, 5.2)
    ax2_r.spines["right"].set_color(C_AMBER)

    for i, r in enumerate(ref):
        ax2.text(i, r + 0.1, f"{r:.1f}x", ha="center", fontsize=8.3, fontweight="bold", color="#FCA5A5")

    h1, lbl1 = ax2.get_legend_handles_labels()
    h2, lbl2 = ax2_r.get_legend_handles_labels()
    ax2.legend(h1 + h2, lbl1 + lbl2, loc="upper right", frameon=True, facecolor="#1F2937", edgecolor=C_GRID, labelcolor=C_TEXT, fontsize=8.2)

    add_footer(fig, "Fonte: telemetria_oscilacao_percepcao_usuario_olist.csv | Virada na Sem 4: CSAT 2,1 -> 4,8 (+128%) e Reformulações 3,3x -> 0,1x")
    out = os.path.join(ASSETS_DIR, "fig4_curva_oscilacao_csat_fcr_6semanas.png")
    plt.savefig(out, dpi=300, bbox_inches="tight", facecolor=BG_FIG)
    plt.close()
    print("Gerado:", out)


# ==============================================================================
# FIG 5: Governança HITL e Economia FinOps com Prompt Caching
# ==============================================================================
def plot_fig5():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.5, 6.4), facecolor=BG_FIG)
    fig.suptitle("Governança Human-in-the-Loop (HITL) & Economia FinOps com Prompt Caching",
                 fontsize=14, fontweight="bold", color=C_TEXT, y=0.98)

    # Painel Esquerdo: Matriz de Decisão HITL (v1.0 vs v1.1)
    cats = ["Escalonamento Correto\n(Verdadeiro Positivo)", "Automação Direta Segura\n(Verdadeiro Negativo)", "Sub-Escalonamento Crítico\n(Falso Negativo — Risco!)"]
    v1_h = [1, 10, 5]
    v11_h = [6, 10, 0]
    x = np.arange(len(cats))
    w = 0.35

    b1 = ax1.bar(x - w/2, v1_h, w, label="v1.0 (5 Omissões Críticas!)", color=C_RED, alpha=0.85)
    b2 = ax1.bar(x + w/2, v11_h, w, label="v1.1 (0 Omissões Críticas)", color=C_GREEN, alpha=0.92)
    style_ax(ax1, "Precisão de Acionamento de Revisão Humana (16 Cenários)", ylabel="Quantidade de Cenários")
    ax1.set_xticks(x)
    ax1.set_xticklabels(cats, color=C_SUB, fontsize=8.3)
    ax1.set_ylim(0, 12.5)
    ax1.legend(loc="upper right", frameon=True, facecolor="#1F2937", edgecolor=C_GRID, labelcolor=C_TEXT, fontsize=8.2)

    for b in b1:
        h = b.get_height()
        ax1.text(b.get_x() + b.get_width()/2, h + 0.25, f"{int(h)}", ha="center", fontweight="bold", fontsize=9, color="#FCA5A5")
    for b in b2:
        h = b.get_height()
        ax1.text(b.get_x() + b.get_width()/2, h + 0.25, f"{int(h)}", ha="center", fontweight="bold", fontsize=9, color="#6EE7B7")

    # Painel Direito: FinOps (Tokens Totais vs Cache + Custo Total nos 16 Cenários)
    fin = df_sp.groupby("Versao")[["Tokens_Total", "Tokens_Lidos_Em_Cache", "Custo_Estimado_USD"]].sum()
    vers = ["v1.0 (Sem Cache)", "v1.1 (Prompt Cache 53%)"]
    tok_norm = [
        fin.loc["v1.0", "Tokens_Total"] - fin.loc["v1.0", "Tokens_Lidos_Em_Cache"],
        fin.loc["v1.1", "Tokens_Total"] - fin.loc["v1.1", "Tokens_Lidos_Em_Cache"],
    ]
    tok_cache = [fin.loc["v1.0", "Tokens_Lidos_Em_Cache"], fin.loc["v1.1", "Tokens_Lidos_Em_Cache"]]
    custos = [fin.loc["v1.0", "Custo_Estimado_USD"], fin.loc["v1.1", "Custo_Estimado_USD"]]

    x2 = np.arange(len(vers))
    ax2.bar(x2, tok_norm, width=0.48, label="Tokens Processados (Full Price)", color=C_BLUE, alpha=0.88)
    ax2.bar(x2, tok_cache, width=0.48, bottom=tok_norm, label="Tokens Lidos em Cache (Desconto)", color=C_PURPLE, alpha=0.92)
    style_ax(ax2, "Consumo de Tokens & Custo Total no Lote (16 Cenários)", ylabel="Total de Tokens")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(vers, color=C_SUB, fontsize=9)
    ax2.set_ylim(0, 24500)
    ax2.legend(loc="upper right", frameon=True, facecolor="#1F2937", edgecolor=C_GRID, labelcolor=C_TEXT, fontsize=8.2)

    ax2.text(0, fin.loc["v1.0", "Tokens_Total"] + 500,
             f"20.125 tok\nCusto: US$ {custos[0]:.4f}", ha="center", fontsize=8.8, fontweight="bold", color="#FCA5A5")
    ax2.text(1, fin.loc["v1.1", "Tokens_Total"] + 500,
             f"15.246 tok (6.080 em cache)\nCusto: US$ {custos[1]:.4f} (-38,3%)", ha="center", fontsize=8.8, fontweight="bold", color="#6EE7B7")

    add_footer(fig, "Fonte: telemetria_spans_detalhados_olist.csv | HITL elimina 100% dos falsos negativos críticos; Prompt Caching reduz custo por lote em 38,3%")
    out = os.path.join(ASSETS_DIR, "fig5_governanca_hitl_e_finops_caching.png")
    plt.savefig(out, dpi=300, bbox_inches="tight", facecolor=BG_FIG)
    plt.close()
    print("Gerado:", out)


# ==============================================================================
# FIG 6: Matriz Ponderada de Seleção de Plataformas (Framework Ideal - Cap. 2)
# ==============================================================================
def plot_fig6():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.5, 6.4), facecolor=BG_FIG,
                                   gridspec_kw={"width_ratios": [1.35, 1]})
    fig.suptitle("Benchmarking de Plataformas Low-Code/No-Code — Framework Ideal (Capítulo 2)",
                 fontsize=14, fontweight="bold", color=C_TEXT, y=0.98)

    criterios = [
        "Orquestração & Webhooks (25%)",
        "Controle JSON & Guardrails (25%)",
        "Custo / Self-Host Docker (20%)",
        "Curva Citizen Developer (15%)",
        "Logs, Debug & Auditoria (15%)"
    ]
    plataformas = ["n8n (Escolhida)", "Dify", "Flowise", "Langflow", "Make"]
    pesos = np.array([0.25, 0.25, 0.20, 0.15, 0.15])

    # Notas de 0 a 10 por critério
    scores = np.array([
        [9.5, 9.5, 9.8, 8.5, 9.2],  # n8n
        [8.2, 8.0, 8.5, 9.0, 8.5],  # Dify
        [7.5, 7.8, 8.8, 7.5, 7.2],  # Flowise
        [7.2, 8.2, 8.5, 7.0, 7.4],  # Langflow
        [8.5, 6.8, 5.5, 9.2, 7.8],  # Make
    ])

    im = ax1.imshow(scores, cmap="YlGnBu", aspect="auto", vmin=5, vmax=10)
    ax1.set_facecolor(BG_AX)
    ax1.set_title("Matriz de Avaliação por Critério (Escala 0 a 10)", fontsize=11, fontweight="bold", color=C_TEXT, pad=12)
    ax1.set_xticks(np.arange(len(criterios)))
    ax1.set_xticklabels(["Orquestração\n(25%)", "JSON/Guardrails\n(25%)", "Self-Host/TCO\n(20%)", "Citizen Dev\n(15%)", "Logs/Auditoria\n(15%)"],
                        color=C_SUB, fontsize=8.3)
    ax1.set_yticks(np.arange(len(plataformas)))
    ax1.set_yticklabels(plataformas, color=C_TEXT, fontsize=9, fontweight="bold")

    for i in range(len(plataformas)):
        for j in range(len(criterios)):
            val = scores[i, j]
            txt_c = "#0D131F" if val >= 8.3 else "#F9FAFB"
            ax1.text(j, i, f"{val:.1f}", ha="center", va="center", color=txt_c, fontsize=9.5, fontweight="bold")

    # Painel Direito: Score Final Ponderado
    finais = scores @ pesos
    order = np.argsort(finais)
    p_ord = [plataformas[i] for i in order]
    f_ord = [finais[i] for i in order]
    colors_bar = [C_GREEN if "n8n" in p else C_BLUE for p in p_ord]

    y2 = np.arange(len(p_ord))
    bars = ax2.barh(y2, f_ord, color=colors_bar, height=0.55, alpha=0.92)
    style_ax(ax2, "Score Final Ponderado (0 a 10)", xlabel="Pontuação Ponderada")
    ax2.set_yticks(y2)
    ax2.set_yticklabels(p_ord, color=C_TEXT, fontsize=9, fontweight="bold")
    ax2.set_xlim(0, 10.8)

    for b in bars:
        w_val = b.get_width()
        ax2.text(w_val + 0.15, b.get_y() + b.get_height()/2, f"{w_val:.2f}", va="center",
                 fontsize=9.5, fontweight="bold", color=C_TEXT)

    add_footer(fig, "Fonte: Critérios do Framework Ideal (Capítulo 2 / Aula 1) aplicados ao Case Olist | n8n vence pela união de Webhooks, Code Nodes JS, Docker local e baixo TCO")
    out = os.path.join(ASSETS_DIR, "fig6_matriz_selecao_plataformas_fase3.png")
    plt.savefig(out, dpi=300, bbox_inches="tight", facecolor=BG_FIG)
    plt.close()
    print("Gerado:", out)


if __name__ == "__main__":
    plot_fig1()
    plot_fig2()
    plot_fig3()
    plot_fig4()
    plot_fig5()
    plot_fig6()
    print("\nTodos os 6 gráficos executivos (300 DPI) foram gerados com sucesso em:", ASSETS_DIR)
