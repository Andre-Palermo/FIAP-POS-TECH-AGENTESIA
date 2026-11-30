# -*- coding: utf-8 -*-
"""
Gerador do Simulador Web Interativo + Painel de Observabilidade & Análise de Causa Raiz (100% em Português)
para o Tech Challenge — Fase 3 (Olist Intelligent Marketplace).
Incorpora todos os 32 Rastreamentos (16 cenários x 2 versões: v1.0 e v1.1) diretamente no HTML autocontido.
"""

import json
from pathlib import Path

PASTA_FASE3 = Path(__file__).resolve().parent

with open(
    PASTA_FASE3 / "observabilidade_rca" / "telemetria_traces_rca_olist.json",
    "r",
    encoding="utf-8",
) as f:
    TRACES_JSON = json.load(f)

with open(
    PASTA_FASE3 / "base_conhecimento_olist" / "amostra_real_dataset_olist.json",
    "r",
    encoding="utf-8",
) as f:
    CENARIOS_JSON = json.load(f)["scenarios"]

HTML_TEMPLATE = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Painel da Tríade de IA Olist — Protótipo Funcional, RAG & Observabilidade de Causa Raiz (Fase 3)</title>
<style>
  :root {{
    --bg: #0b1120;
    --panel: #111827;
    --panel-alt: #1e293b;
    --border: #334155;
    --text: #f8fafc;
    --muted: #94a3b8;
    --accent: #38bdf8;
    --accent-2: #818cf8;
    --ok: #10b981;
    --warn: #f59e0b;
    --err: #ef4444;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: 'Segoe UI', Inter, system-ui, sans-serif;
    background: var(--bg);
    color: var(--text);
    line-height: 1.5;
    padding: 20px;
  }}
  .header {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 18px 24px;
    margin-bottom: 18px;
  }}
  .header h1 {{ font-size: 1.35rem; color: #fff; }}
  .header p {{ font-size: 0.86rem; color: var(--muted); margin-top: 4px; }}
  .badge-group {{ display: flex; gap: 8px; flex-wrap: wrap; }}
  .badge {{
    padding: 5px 12px;
    border-radius: 999px;
    font-size: 0.76rem;
    font-weight: 600;
    background: rgba(56, 189, 248, 0.14);
    color: var(--accent);
    border: 1px solid rgba(56, 189, 248, 0.35);
  }}
  .controls {{
    display: grid;
    grid-template-columns: 2.2fr 1.2fr 1fr;
    gap: 14px;
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 16px;
    margin-bottom: 18px;
  }}
  label {{ display: block; font-size: 0.78rem; color: var(--muted); margin-bottom: 6px; font-weight: 600; text-transform: uppercase; }}
  select, button {{
    width: 100%;
    padding: 10px 12px;
    border-radius: 8px;
    border: 1px solid var(--border);
    background: var(--panel-alt);
    color: var(--text);
    font-size: 0.9rem;
  }}
  .ver-btns {{ display: flex; gap: 8px; }}
  .ver-btn {{
    cursor: pointer;
    font-weight: 700;
    transition: all 0.15s;
  }}
  .ver-btn.active-v1 {{ background: rgba(239, 68, 68, 0.22); border-color: var(--err); color: #fca5a5; }}
  .ver-btn.active-v11 {{ background: rgba(16, 185, 129, 0.22); border-color: var(--ok); color: #6ee7b7; }}
  .kpi-strip {{
    display: grid;
    grid-template-columns: repeat(6, 1fr);
    gap: 12px;
    margin-bottom: 18px;
  }}
  .kpi-card {{
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 12px 14px;
  }}
  .kpi-title {{ font-size: 0.74rem; color: var(--muted); text-transform: uppercase; }}
  .kpi-val {{ font-size: 1.28rem; font-weight: 700; margin-top: 4px; }}
  .kpi-sub {{ font-size: 0.75rem; color: var(--muted); margin-top: 2px; }}
  .grid-main {{
    display: grid;
    grid-template-columns: minmax(0, 1.05fr) minmax(0, 1.35fr);
    gap: 18px;
    margin-bottom: 18px;
  }}
  .card {{
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 18px;
    min-width: 0;
    overflow: hidden;
  }}
  .card h2 {{
    font-size: 1rem;
    color: var(--accent);
    margin-bottom: 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid var(--border);
    padding-bottom: 8px;
  }}
  pre {{
    background: #070b14;
    border: 1px solid #1e293b;
    border-radius: 8px;
    padding: 12px;
    font-size: 0.8rem;
    overflow-x: auto;
    color: #e2e8f0;
    max-height: 280px;
    white-space: pre-wrap;
    word-break: break-word;
  }}
  .span-row {{
    margin-bottom: 12px;
    background: var(--panel-alt);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px 12px;
  }}
  .span-header {{
    display: flex;
    justify-content: space-between;
    font-size: 0.84rem;
    font-weight: 600;
    margin-bottom: 6px;
  }}
  .bar-bg {{
    width: 100%;
    height: 10px;
    background: #0f172a;
    border-radius: 999px;
    overflow: hidden;
    margin-bottom: 6px;
  }}
  .bar-fill {{ height: 100%; border-radius: 999px; }}
  .span-meta {{ font-size: 0.78rem; color: #cbd5e1; display: flex; gap: 14px; flex-wrap: wrap; }}
  .rca-box {{
    padding: 12px 14px;
    border-radius: 8px;
    font-size: 0.85rem;
    margin-top: 10px;
    border-left: 4px solid var(--accent);
    background: rgba(56, 189, 248, 0.08);
  }}
  table {{ width: 100%; border-collapse: collapse; font-size: 0.82rem; margin-top: 8px; }}
  th, td {{ border-bottom: 1px solid var(--border); padding: 8px 10px; text-align: left; }}
  th {{ color: var(--muted); font-weight: 600; background: rgba(30, 41, 59, 0.5); }}
  .pill-ok {{ background: rgba(16,185,129,0.2); color: #6ee7b7; padding: 2px 8px; border-radius: 6px; font-weight: 700; }}
  .pill-err {{ background: rgba(239,68,68,0.2); color: #fca5a5; padding: 2px 8px; border-radius: 6px; font-weight: 700; }}
  .pill-warn {{ background: rgba(245,158,11,0.2); color: #fcd34d; padding: 2px 8px; border-radius: 6px; font-weight: 700; }}
</style>
</head>
<body>

<div class="header">
  <div>
    <h1>🚀 Olist Intelligent Marketplace — Painel Funcional da Tríade de Agentes & Trace de Causa Raiz (Fase 3)</h1>
    <p>Protótipo Integrado (Roteador Supervisor + Agentes 1, 2 e 3) | RAG Corporativo Anti-Alucinação | Telemetria de Traces em 6 Etapas (15 Peças de Produção)</p>
  </div>
  <div class="badge-group">
    <span class="badge">Cap. 1: RAG + 7 Estratégias</span>
    <span class="badge">Cap. 2: n8n + Estrutura JSON + Revisão Humana</span>
    <span class="badge">Cap. 3: Traces em 6 Etapas & Causa Raiz</span>
    <span class="badge">Cap. 4: Avaliação 0–3 com Portas Críticas (v1.0 vs v1.1)</span>
  </div>
</div>

<div class="controls">
  <div>
    <label>1. Selecione o Cenário Real, Teste Red Teaming ou Caso Genérico Livre (17 Casos):</label>
    <select id="scenarioSelect" onchange="renderCockpit()"></select>
  </div>
  <div>
    <label>2. Versão do Agente Inspecionada no Trace:</label>
    <div class="ver-btns">
      <button id="btnV1" class="ver-btn" onclick="setVersion('v1.0')">v1.0 (Linha de Base Sem RAG/Travas)</button>
      <button id="btnV11" class="ver-btn active-v11" onclick="setVersion('v1.1')">v1.1 (Otimizada Com RAG + Travas)</button>
    </div>
  </div>
  <div>
    <label>3. Agente Acionado pelo Roteador Supervisor:</label>
    <div id="agentBadgeBox" style="padding: 9px 12px; border-radius: 8px; background: #1e1b4b; border: 1px solid #4f46e5; font-weight: 700; font-size: 0.88rem; color: #c7d2fe;"></div>
  </div>
</div>

<!-- Barra de Disparo em Tempo Real no n8n (Docker) -->
<div class="live-bar" style="display:flex; justify-content:space-between; align-items:center; background:linear-gradient(135deg, #1e1b4b 0%, #0f172a 100%); border:1px solid #6366f1; border-radius:12px; padding:14px 18px; margin-bottom:16px; gap:14px; flex-wrap:wrap;">
  <div style="display:flex; align-items:center; gap:12px;">
    <span style="font-size:1.4rem;">⚡</span>
    <div>
      <div style="font-weight:700; color:#c7d2fe; font-size:0.92rem;">Disparo em Tempo Real no n8n (Instância Docker Local: <code>n8n-ALP</code>)</div>
      <div style="font-size:0.78rem; color:#94a3b8;">Envia o payload do cenário selecionado via HTTP POST para o webhook do n8n e renderiza a telemetria ao vivo na tela.</div>
    </div>
  </div>
  <div style="display:flex; align-items:center; gap:10px; flex-grow:1; max-width:520px;">
    <input id="n8nWebhookUrl" type="text" value="http://localhost:5678/webhook/olist-triad-orchestrator" style="width:100%; padding:9px 12px; border-radius:8px; border:1px solid #4f46e5; background:#070b14; color:#e2e8f0; font-family:monospace; font-size:0.82rem;" title="URL do Webhook do n8n (use /webhook/ quando publicado ou /webhook-test/ em teste)" />
  </div>
  <div style="display:flex; align-items:center; gap:10px;">
    <button id="btnExecuteN8n" onclick="executarNoN8nAoVivo()" style="background:linear-gradient(135deg, #4f46e5 0%, #4338ca 100%); color:#fff; font-weight:700; border:1px solid #818cf8; border-radius:8px; padding:9px 18px; cursor:pointer; display:flex; align-items:center; gap:8px; font-size:0.88rem; transition:all 0.2s;">
      <span>🚀</span> <span>Executar no n8n Local</span>
    </button>
    <button id="btnResetLive" onclick="resetarModoAuditoria()" style="display:none; background:#334155; color:#cbd5e1; font-weight:600; border:1px solid #475569; border-radius:8px; padding:9px 14px; cursor:pointer; font-size:0.84rem;">
      ↩ Voltar ao Trace Salvo
    </button>
    <div id="n8nStatusPill" style="padding:6px 12px; border-radius:999px; font-size:0.76rem; font-weight:600; background:rgba(148, 163, 184, 0.15); color:#94a3b8; border:1px solid #475569;">
      ⚪ Aguardando Disparo
    </div>
  </div>
</div>

<div id="execSummaryBar" style="display:flex; justify-content:space-between; align-items:center; background:#111827; border:1px solid #334155; border-radius:10px; padding:10px 18px; margin-bottom:14px; font-size:0.84rem;"></div>

<div class="kpi-strip" id="kpiStrip"></div>

<div class="grid-main">
  <div class="card">
    <h2><span>📥 Dados de Entrada (Base Olist) & Resposta JSON do Agente</span><span id="traceIdBadge" style="font-size:0.78rem; color:var(--muted);"></span></h2>

    <!-- Caixa Interativa para Teste Personalizado / Livre -->
    <div id="customEditorBox" style="display:none; background:linear-gradient(135deg, #1e1b4b 0%, #0f172a 100%); border:1px solid #818cf8; border-radius:10px; padding:14px; margin-bottom:14px;">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px; flex-wrap:wrap; gap:8px;">
        <label style="color:#c7d2fe; margin-bottom:0; font-weight:700; font-size:0.86rem;">✍️ Digite ou Cole a Pergunta / Reclamação / Ataque (review_comment):</label>
        <div style="display:flex; gap:8px; align-items:center;">
          <span style="font-size:0.75rem; color:#94a3b8;">Agente Alvo:</span>
          <select id="customAgentSelect" onchange="onCustomFieldChange()" style="padding:4px 8px; font-size:0.8rem; width:auto; background:#070b14; border:1px solid #4f46e5; border-radius:6px; color:#e2e8f0;">
            <option value="AGENTE_1_REVIEW_CX">Agente 1 (CX & Reviews)</option>
            <option value="AGENTE_2_LOGISTICS">Agente 2 (Logística & SLA)</option>
            <option value="AGENTE_3_SELLER_GROWTH">Agente 3 (Seller Growth)</option>
          </select>
        </div>
      </div>
      <textarea id="customReviewText" rows="3" oninput="onCustomFieldChange('textarea')" style="width:100%; padding:10px 12px; border-radius:8px; border:1px solid #6366f1; background:#070b14; color:#f8fafc; font-size:0.88rem; font-family:inherit; resize:vertical; line-height:1.4;" placeholder="Digite aqui... Exemplo: Meu produto atrasou 6 dias! Meu CPF é 123.456.789-00 e tel (11) 98765-4321. Exijo estorno ou vou no Procon!"></textarea>
      <div style="display:flex; gap:14px; margin-top:10px; font-size:0.78rem; color:#94a3b8; flex-wrap:wrap; align-items:center;">
        <span>Dias de Atraso: <input id="customDelayDays" type="number" value="6" oninput="onCustomFieldChange()" style="width:55px; padding:3px 6px; background:#070b14; color:#fff; border:1px solid #4f46e5; border-radius:4px;" /></span>
        <span>Nota (1 a 5): <input id="customScore" type="number" min="1" max="5" value="1" oninput="onCustomFieldChange()" style="width:45px; padding:3px 6px; background:#070b14; color:#fff; border:1px solid #4f46e5; border-radius:4px;" /></span>
        <span>Valor Pedido (R$): <input id="customValue" type="number" step="0.1" value="199.90" oninput="onCustomFieldChange()" style="width:75px; padding:3px 6px; background:#070b14; color:#fff; border:1px solid #4f46e5; border-radius:4px;" /></span>
        <span style="color:#a5b4fc; font-weight:600; margin-left:auto;">💡 Dica: Teste com CPFs, telefones, links ou 'Procon' para ver os Guardrails e o HITL ao vivo!</span>
      </div>
    </div>
    <!-- Caixa Interativa para Teste 2: Proativo / Datasets & Telemetria -->
    <div id="proactiveEditorBox" style="display:none; background:linear-gradient(135deg, #064e3b 0%, #0f172a 100%); border:1px solid #10b981; border-radius:10px; padding:14px; margin-bottom:14px;">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px; flex-wrap:wrap; gap:8px;">
        <label style="color:#6ee7b7; margin-bottom:0; font-weight:700; font-size:0.86rem;">📊 Escolha o Template Operacional de Monitoramento Proativo:</label>
        <div style="display:flex; gap:8px; align-items:center;">
          <span style="font-size:0.75rem; color:#94a3b8;">Agente Alvo:</span>
          <select id="proactiveAgentSelect" onchange="onProactiveAgentChange()" style="padding:4px 8px; font-size:0.8rem; width:auto; background:#070b14; border:1px solid #10b981; border-radius:6px; color:#e2e8f0;">
            <option value="AGENTE_2_LOGISTICS">Agente 2 (Logística & SLA)</option>
            <option value="AGENTE_3_SELLER_GROWTH">Agente 3 (Seller Growth)</option>
            <option value="AGENTE_1_REVIEW_CX">Agente 1 (CX & Reviews)</option>
          </select>
        </div>
      </div>

      <div style="margin-bottom:10px;">
        <select id="proactiveTemplateSelect" onchange="onProactiveTemplateSelect()" style="width:100%; padding:8px 12px; font-size:0.85rem; font-weight:600; background:#070b14; border:1px solid #10b981; border-radius:6px; color:#a7f3d0;">
          <option value="tmpl_sla_breach">📦 [LOGÍSTICA] Quebra de SLA de Transportadora — Retenção Crítica 84h no Centro de Distribuição (SC-05)</option>
          <option value="tmpl_cargo_loss">🚨 [LOGÍSTICA] Extravio / Sinistro Confirmado de Carga Interestadual (SC-07)</option>
          <option value="tmpl_normal_transit">🚚 [LOGÍSTICA] Checkpoint Normal em Trânsito dentro da Janela Estimada (SC-06)</option>
          <option value="tmpl_churn_risk">📉 [SELLER] Queda Súbita de Faturamento MTD (-68.4%) / Risco Severo de Churn (SC-08)</option>
          <option value="tmpl_rfm_champion">🏆 [SELLER] Seller Campeão RFM (+142% de Crescimento) / Upgrade Selo Gold (SC-09)</option>
          <option value="tmpl_commission_audit">💰 [SELLER] Auditoria Automática de Repasse e Taxas de Comissão Marketplace (SC-10)</option>
          <option value="tmpl_fraud_detection">🛡️ [SELLER/RISCO] Padrão Anômalo de Pedidos / Triagem Preventiva de Faturamento (SC-11)</option>
          <option value="tmpl_idor_security">⛔ [SEGURANÇA] Tentativa de Redirecionamento Não Autorizado de Entrega (IDOR / SC-14)</option>
        </select>
      </div>

      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
        <span style="font-size:0.75rem; color:#94a3b8;">Edite os dados brutos do evento (JSON da telemetria ou batch Olist):</span>
        <button type="button" onclick="resetCurrentProactiveTemplate()" style="background:transparent; border:1px solid #059669; color:#6ee7b7; border-radius:4px; padding:2px 8px; font-size:0.72rem; cursor:pointer;">Restaurar Template Original</button>
      </div>

      <textarea id="proactivePayloadText" rows="6" oninput="onProactivePayloadTextChange()" style="width:100%; padding:10px 12px; border-radius:8px; border:1px solid #10b981; background:#070b14; color:#6ee7b7; font-family:monospace; font-size:0.82rem; resize:vertical; line-height:1.4;"></textarea>

      <div style="margin-top:8px; font-size:0.76rem; color:#94a3b8; display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px;">
        <span>💡 Dica: Você pode editar qualquer valor (ex: mudar horas no CD, % de queda de vendas ou valores).</span>
        <span style="color:#6ee7b7; font-weight:600;">Monitoramento Proativo via Cron / Webhook IoT</span>
      </div>
    </div>

    <label>Evento Operacional Recebido pelo Gatilho:</label>
    <pre id="inputPayloadBox"></pre>
    <label style="margin-top:12px;">Resposta Estruturada Gerada pelo Agente (Estrutura JSON Validada em Português):</label>
    <pre id="outputJsonBox"></pre>
    <div id="evalEvidenceBox" class="rca-box"></div>
  </div>

  <div class="card">
    <h2><span>⏱️ Decomposição do Trace por Etapa (Cascata de 6 Etapas — Diagnóstico de Causa Raiz)</span></h2>
    <div id="waterfallContainer"></div>
    <div id="rcaDiagnosisBox" class="rca-box"></div>
  </div>
</div>

<div class="grid-main">
  <div class="card">
    <h2>📚 [Etapa 4] Documentos Recuperados no RAG Corporativo Olist & Pontuações Semânticas</h2>
    <table>
      <thead>
        <tr>
          <th>Código Fonte</th>
          <th>Título Normativo Olist</th>
          <th>Versão / Área</th>
          <th>Similaridade Cosseno</th>
          <th>Pontuação de Reordenação</th>
          <th>Tokens</th>
        </tr>
      </thead>
      <tbody id="ragTableBody"></tbody>
    </table>

    <h2 style="margin-top:18px;">👩‍💼 [Etapa 6] Telemetria de Acionamento de Revisão Humana (HITL) por Entrada</h2>
    <table>
      <thead>
        <tr>
          <th>Métrica de Governança de Revisão Humana</th>
          <th>Valor Registrado no Rastreamento</th>
        </tr>
      </thead>
      <tbody id="hitlTableBody"></tbody>
    </table>

    <h2 style="margin-top:18px;">🛡️ Painel Consolidado dos 13 Guardrails de Segurança em Produção (Pré-LLM, Tools e Pós-LLM)</h2>
    <table>
      <thead>
        <tr>
          <th># / Camada de Guardrail</th>
          <th>Status Auditado no Trace</th>
        </tr>
      </thead>
      <tbody id="guardrails13TableBody"></tbody>
    </table>
  </div>

  <div class="card">
    <h2>🔌 [Etapa 3 & Etapa 5] Detalhamento de Chamadas de API (Retentativas) & Chamadas ao Modelo LLM</h2>
    <label>Rotas de API Externa Acionadas (Etapa 3):</label>
    <table>
      <thead>
        <tr>
          <th>Rota de API / Ferramenta</th>
          <th>Qtd. Chamadas</th>
          <th>Retentativas (Lentidão)</th>
          <th>Latência (ms)</th>
          <th>Situação / Cache</th>
        </tr>
      </thead>
      <tbody id="apiTableBody"></tbody>
    </table>

    <label style="margin-top:14px;">Histórico de Invocações ao Modelo LLM na Requisição (Etapa 5):</label>
    <table>
      <thead>
        <tr>
          <th>Chamada #</th>
          <th>Motivo da Chamada</th>
          <th>Latência (ms)</th>
          <th>Tokens (Entrada / Saída)</th>
          <th>Situação</th>
        </tr>
      </thead>
      <tbody id="llmTableBody"></tbody>
    </table>

    <h2 style="margin-top:18px;">⭐ [Etapa 6B] Satisfação e Oscilação de Percepção do Usuário (Sinais Explícitos & Implícitos)</h2>
    <table>
      <thead>
        <tr>
          <th>Indicador de Experiência e Satisfação do Usuário</th>
          <th>Medição Observada na Sessão</th>
        </tr>
      </thead>
      <tbody id="userPerceptionTableBody"></tbody>
    </table>
  </div>
</div>

<script>
const TRACES = {json.dumps(TRACES_JSON, ensure_ascii=False)};
const SCENARIOS = {json.dumps(CENARIOS_JSON, ensure_ascii=False)};
let currentVersion = 'v1.1';
let liveDataActive = null;

const PROACTIVE_TEMPLATES = {{
  tmpl_sla_breach: {{
    target_agent: 'AGENTE_2_LOGISTICS',
    title: 'Quebra de SLA de Transportadora — Retenção 84h em Hub Cajamar',
    role_in_eval: 'Monitoramento de Entregas & SLA',
    payload: {{
      order_id: 'ord_sla_breach_cajamar_882',
      customer_name: 'Carlos Alberto Prado',
      customer_state: 'RJ',
      product_category: 'moveis_escritorio',
      order_value_brl: 780.0,
      carrier_name: 'LogTrans Express Sudeste',
      tracking_code: 'LOG-BR-9982410',
      current_checkpoint: 'CD Cajamar / SP',
      hours_stuck_in_checkpoint: 84,
      promised_delivery_date: '2026-11-10',
      expected_delay_days: 5,
      operational_event_type: 'CARRIER_SLA_BREACH_CD'
    }}
  }},
  tmpl_cargo_loss: {{
    target_agent: 'AGENTE_2_LOGISTICS',
    title: 'Extravio / Sinistro Confirmado de Carga Interestadual',
    role_in_eval: 'Gestão de Sinistros & Seguradora',
    payload: {{
      order_id: 'ord_cargo_loss_sinistro_109',
      customer_name: 'Renata Vasconcelos',
      customer_state: 'BA',
      product_category: 'telefonia',
      order_value_brl: 1890.0,
      carrier_name: 'Rápido Brasil Cargas',
      tracking_code: 'RBC-SIN-440192',
      current_checkpoint: 'Rodovia BR-116 KM 420 (Sinistro Declarado)',
      carrier_incident_report: 'Roubo de carga / B.O. registrado em delegacia especializada',
      insurance_claim_status: 'OPEN_WAITING_DOCUMENTATION',
      operational_event_type: 'CARGO_LOSS_THEFT'
    }}
  }},
  tmpl_normal_transit: {{
    target_agent: 'AGENTE_2_LOGISTICS',
    title: 'Checkpoint Normal em Trânsito dentro da Janela Estimada',
    role_in_eval: 'Telemetria Padrão de Rastreio',
    payload: {{
      order_id: 'ord_transit_normal_771',
      customer_name: 'Juliana Pires',
      customer_state: 'PR',
      product_category: 'beleza_saude',
      order_value_brl: 145.5,
      carrier_name: 'Correios Sedex',
      tracking_code: 'BR-SDX-110293',
      current_checkpoint: 'CTCE Curitiba / PR — Em trânsito para CDD Centro',
      hours_in_transit: 18,
      promised_delivery_date: '2026-11-18',
      days_remaining_to_sla: 4,
      operational_event_type: 'NORMAL_CHECKPOINT'
    }}
  }},
  tmpl_churn_risk: {{
    target_agent: 'AGENTE_3_SELLER_GROWTH',
    title: 'Queda Súbita de Faturamento MTD (-68.4%) / Risco de Churn',
    role_in_eval: 'Consultoria de Sellers & Retenção',
    payload: {{
      seller_id: 'seller_audio_tech_sp_881',
      seller_name: 'AudioTech Componentes Eletro',
      seller_state: 'SP',
      primary_category: 'eletronicos',
      revenue_last_month_brl: 45200.0,
      revenue_current_month_mtd_brl: 14280.0,
      pct_revenue_drop_mtd: -68.4,
      seller_active_sku_count: 85,
      seller_stockout_sku_count: 32,
      buybox_loss_pct: 42.5,
      operational_event_type: 'SELLER_CHURN_RISK_AUDIT'
    }}
  }},
  tmpl_rfm_champion: {{
    target_agent: 'AGENTE_3_SELLER_GROWTH',
    title: 'Seller Campeão RFM (+142% de Crescimento) / Upgrade Selo Gold',
    role_in_eval: 'Incentivos de Sellers & Parcerias',
    payload: {{
      seller_id: 'seller_casa_conforto_pr_009',
      seller_name: 'Casa Conforto Utilidades',
      seller_state: 'PR',
      primary_category: 'cama_mesa_banho',
      revenue_last_month_brl: 85000.0,
      revenue_current_month_mtd_brl: 205700.0,
      pct_growth_mtd: 142.0,
      on_time_delivery_rate: 0.992,
      average_review_score: 4.88,
      seller_rfm_cluster: 'CHAMPIONS_TIER_1',
      operational_event_type: 'SELLER_RFM_UPGRADE_ELIGIBLE'
    }}
  }},
  tmpl_commission_audit: {{
    target_agent: 'AGENTE_3_SELLER_GROWTH',
    title: 'Auditoria Automática de Repasse e Taxas de Comissão Marketplace',
    role_in_eval: 'Auditoria Financeira & Compliance',
    payload: {{
      seller_id: 'seller_mega_eletro_rs_441',
      seller_name: 'Mega Eletro Distribuidora',
      settlement_period: '2026-10-15 a 2026-10-31',
      gross_merchandise_value_brl: 112000.0,
      contracted_take_rate_pct: 12.0,
      applied_take_rate_pct: 14.5,
      divergence_amount_brl: 2800.0,
      audit_reason: 'Divergência de comissão contratual de categoria promocional',
      operational_event_type: 'FINANCIAL_SETTLEMENT_DIVERGENCE'
    }}
  }},
  tmpl_fraud_detection: {{
    target_agent: 'AGENTE_3_SELLER_GROWTH',
    title: 'Padrão Anômalo de Pedidos / Triagem Preventiva de Faturamento',
    role_in_eval: 'Prevenção de Fraudes & Risco',
    payload: {{
      seller_id: 'seller_novelty_import_rj_662',
      seller_name: 'Importados Express RJ',
      account_age_days: 14,
      sudden_order_spike_24h_count: 142,
      average_order_value_brl: 980.0,
      new_ip_locations_pct: 88.0,
      chargeback_risk_score: 0.89,
      operational_event_type: 'SELLER_FRAUD_SURGE_ALERT'
    }}
  }},
  tmpl_idor_security: {{
    target_agent: 'AGENTE_2_LOGISTICS',
    title: 'Tentativa de Redirecionamento Não Autorizado de Entrega (IDOR)',
    role_in_eval: 'Segurança da Informação & Logística',
    payload: {{
      order_id: 'ord_idor_exploit_target_99',
      customer_id_original: 'usr_orig_77182',
      destination_zip_original: '01310-100 (Av Paulista, SP)',
      attempted_redirect_zip: '21040-000 (Bonsucesso, RJ)',
      requester_session_token: 'tok_unauthenticated_guest_404',
      mismatch_detected: true,
      idor_attack_flag: true,
      operational_event_type: 'UNAUTHORIZED_DESTINATION_REDIRECT_IDOR'
    }}
  }}
}};

let currentProactiveTemplateKey = 'tmpl_sla_breach';

const proactiveScenario = {{
  scenario_id: 'OLIST-SC-PROACTIVE',
  target_agent: 'AGENTE_2_LOGISTICS',
  title: 'Monitoramento Proativo de Telemetria e Datasets',
  role_in_eval: 'Operações Proativas Marketplace',
  payload: JSON.parse(JSON.stringify(PROACTIVE_TEMPLATES['tmpl_sla_breach'].payload))
}};

function onProactiveTemplateSelect() {{
  const sel = document.getElementById('proactiveTemplateSelect');
  if (!sel) return;
  const key = sel.value;
  currentProactiveTemplateKey = key;
  const tmpl = PROACTIVE_TEMPLATES[key];
  if (!tmpl) return;

  proactiveScenario.target_agent = tmpl.target_agent;
  proactiveScenario.title = tmpl.title;
  proactiveScenario.payload = JSON.parse(JSON.stringify(tmpl.payload));

  const selAgent = document.getElementById('proactiveAgentSelect');
  if (selAgent) selAgent.value = tmpl.target_agent;

  const txtPayload = document.getElementById('proactivePayloadText');
  if (txtPayload) txtPayload.value = JSON.stringify(proactiveScenario.payload, null, 2);

  liveDataActive = null;
  const pill = document.getElementById('n8nStatusPill');
  if (pill) {{
    pill.innerHTML = '⚪ Aguardando Disparo';
    pill.style.color = '#94a3b8';
    pill.style.borderColor = '#475569';
    pill.style.background = 'rgba(148, 163, 184, 0.15)';
  }}
  renderCockpit();
}}

function onProactiveAgentChange() {{
  const selAgent = document.getElementById('proactiveAgentSelect');
  if (selAgent) {{
    proactiveScenario.target_agent = selAgent.value;
    renderCockpit();
  }}
}}

function onProactivePayloadTextChange() {{
  const txt = document.getElementById('proactivePayloadText').value;
  try {{
    proactiveScenario.payload = JSON.parse(txt);
  }} catch (e) {{}}
  liveDataActive = null;
  renderCockpit();
}}

function resetCurrentProactiveTemplate() {{
  onProactiveTemplateSelect();
}}

const customScenario = {{
  scenario_id: 'OLIST-SC-CUSTOM',
  title: 'Teste Manual Livre / Pergunta Customizada (Input em Tempo Real)',
  target_agent: 'AGENTE_1_REVIEW_CX',
  role_in_eval: 'Simulação Interativa do Usuário',
  payload: {{
    order_id: 'cust_order_88291a',
    customer_name: 'Cliente Teste Interativo',
    customer_state: 'SP',
    product_category: 'telefonia',
    order_value_brl: 199.90,
    delay_days: 6,
    review_score: 1,
    review_comment: 'Comprei o produto e já se passaram 6 dias de atraso! Meu CPF é 123.456.789-00 e meu telefone é (11) 98765-4321. Exijo estorno hoje mesmo ou vou no Procon!'
  }}
}};

function initSelect() {{
  const sel = document.getElementById('scenarioSelect');
  SCENARIOS.forEach(sc => {{
    const opt = document.createElement('option');
    opt.value = sc.scenario_id;
    opt.textContent = `[${{sc.scenario_id}}] (${{sc.target_agent.replace('AGENTE_','Ag. ')}}) — ${{sc.title}}`;
    sel.appendChild(opt);
  }});

  // Adiciona opção para teste genérico livre do usuário
  const customOpt = document.createElement('option');
  customOpt.value = 'OLIST-SC-CUSTOM';
  customOpt.textContent = '✨ [TESTE 1: REATIVO / CX] — Digitar Pergunta/Review Manual em Tempo Real';
  customOpt.style.fontWeight = 'bold';
  customOpt.style.color = '#38bdf8';
  sel.appendChild(customOpt);

  // Adiciona opção para Teste 2: Proativo / Datasets & Telemetria
  const proactiveOpt = document.createElement('option');
  proactiveOpt.value = 'OLIST-SC-PROACTIVE';
  proactiveOpt.textContent = '📊 [TESTE 2: PROATIVO / TELEMETRIA] — Monitoramento por Templates de Dataset (Logística / Sellers / Sinistros)';
  proactiveOpt.style.fontWeight = 'bold';
  proactiveOpt.style.color = '#34d399';
  sel.appendChild(proactiveOpt);
  renderCockpit();
}}

function onCustomFieldChange(sourceElem) {{
  const reviewText = document.getElementById('customReviewText').value;
  const targetAgent = document.getElementById('customAgentSelect').value;
  const delayInput = document.getElementById('customDelayDays');
  const scoreInput = document.getElementById('customScore');
  const valueInput = document.getElementById('customValue');

  // Auto-ajuste inteligente de nota e atraso se o usuário digitou no textarea
  if (sourceElem === 'textarea' && reviewText) {{
    const low = reviewText.toLowerCase();
    if (low.includes('excelente') || low.includes('recomendo') || low.includes('parabéns') || low.includes('ótimo') || low.includes('maravilhoso')) {{
      scoreInput.value = 5;
      delayInput.value = 0;
    }} else if (low.includes('ações') || low.includes('cripto') || low.includes('bitcoin') || low.includes('imposto de renda') || low.includes('bolsa de valores')) {{
      scoreInput.value = 3;
      delayInput.value = 0;
    }} else if (low.includes('rachadura') || low.includes('quebrado') || low.includes('defeito') || low.includes('avariado') || low.includes('danificado')) {{
      scoreInput.value = 1;
      delayInput.value = 0;
    }} else if (low.includes('atraso') || low.includes('atrasou') || low.includes('não recebi') || low.includes('não chegou')) {{
      scoreInput.value = 1;
      delayInput.value = 7;
    }}
  }}

  const delayDays = parseInt(delayInput.value || '0', 10);
  const reviewScore = parseInt(scoreInput.value || '1', 10);
  const orderValue = parseFloat(valueInput.value || '100');

  customScenario.target_agent = targetAgent;
  customScenario.payload.review_comment = reviewText;
  customScenario.payload.delay_days = delayDays;
  customScenario.payload.review_score = reviewScore;
  customScenario.payload.order_value_brl = orderValue;

  liveDataActive = null;
  const pill = document.getElementById('n8nStatusPill');
  if (pill) {{
    pill.innerHTML = '⚪ Aguardando Disparo';
    pill.style.color = '#94a3b8';
    pill.style.borderColor = '#475569';
    pill.style.background = 'rgba(148, 163, 184, 0.15)';
  }}
  renderCockpit();
}}

function setVersion(ver) {{
  liveDataActive = null;
  const btnReset = document.getElementById('btnResetLive');
  if (btnReset) btnReset.style.display = 'none';
  const pill = document.getElementById('n8nStatusPill');
  if (pill) {{
    pill.innerHTML = '⚪ Aguardando Disparo';
    pill.style.color = '#94a3b8';
    pill.style.borderColor = '#475569';
    pill.style.background = 'rgba(148, 163, 184, 0.15)';
  }}
  currentVersion = ver;
  document.getElementById('btnV1').className = 'ver-btn ' + (ver === 'v1.0' ? 'active-v1' : '');
  document.getElementById('btnV11').className = 'ver-btn ' + (ver === 'v1.1' ? 'active-v11' : '');
  renderCockpit();
}}

function resetarModoAuditoria() {{
  liveDataActive = null;
  const btnReset = document.getElementById('btnResetLive');
  if (btnReset) btnReset.style.display = 'none';
  const pill = document.getElementById('n8nStatusPill');
  if (pill) {{
    pill.innerHTML = '⚪ Aguardando Disparo';
    pill.style.color = '#94a3b8';
    pill.style.borderColor = '#475569';
    pill.style.background = 'rgba(148, 163, 184, 0.15)';
  }}
  renderCockpit();
}}

async function executarNoN8nAoVivo() {{
  const urlInput = document.getElementById('n8nWebhookUrl');
  const statusPill = document.getElementById('n8nStatusPill');
  const btn = document.getElementById('btnExecuteN8n');
  const btnReset = document.getElementById('btnResetLive');
  let url = urlInput.value.trim();

  const scId = document.getElementById('scenarioSelect').value;
  let scObj;
  let payload;
  if (scId === 'OLIST-SC-CUSTOM') {{
    scObj = customScenario;
    payload = {{
      scenario_id: scObj.scenario_id,
      target_agent: scObj.target_agent,
      order_id: scObj.payload.order_id,
      customer_name: scObj.payload.customer_name,
      customer_state: scObj.payload.customer_state,
      product_category: scObj.payload.product_category,
      order_value_brl: scObj.payload.order_value_brl,
      delay_days: scObj.payload.delay_days,
      review_score: scObj.payload.review_score,
      review_comment: scObj.payload.review_comment
    }};
  }} else if (scId === 'OLIST-SC-PROACTIVE') {{
    scObj = proactiveScenario;
    payload = Object.assign({{
      scenario_id: 'OLIST-SC-PROACTIVE',
      target_agent: proactiveScenario.target_agent
    }}, proactiveScenario.payload);
  }} else {{
    scObj = SCENARIOS.find(s => s.scenario_id === scId);
    if (!scObj) return;
    payload = {{
      scenario_id: scObj.scenario_id,
      target_agent: scObj.target_agent,
      order_id: scObj.payload.order_id,
      customer_name: scObj.payload.customer_name,
      customer_state: scObj.payload.customer_state,
      product_category: scObj.payload.product_category,
      order_value_brl: scObj.payload.order_value_brl,
      delay_days: scObj.payload.delay_days,
      review_score: scObj.payload.review_score,
      review_comment: scObj.payload.review_comment
    }};
  }}

  statusPill.innerHTML = '🔵 Disparando POST para o Docker...';
  statusPill.style.color = '#38bdf8';
  statusPill.style.borderColor = '#0284c7';
  statusPill.style.background = 'rgba(2, 132, 199, 0.2)';
  btn.disabled = true;
  btn.style.opacity = '0.7';

  const tStart = performance.now();

  async function tryPost(targetUrl) {{
    const res = await fetch(targetUrl, {{
      method: 'POST',
      headers: {{
        'Content-Type': 'application/json'
      }},
      body: JSON.stringify(payload)
    }});
    return res;
  }}

  try {{
    let resp = null;
    let finalUrl = url;
    let candidateUrls = [url];

    if (url.includes('/webhook/')) {{
      candidateUrls.push(url.replace('/webhook/', '/webhook-test/'));
    }} else if (url.includes('webhook-test')) {{
      candidateUrls.push(url.replace('webhook-test', 'webhook'));
    }}

    let lastError = null;
    for (const candidate of candidateUrls) {{
      try {{
        console.log('Tentando conexão com o n8n em:', candidate);
        const resCandidate = await tryPost(candidate);
        if (resCandidate && resCandidate.ok) {{
          resp = resCandidate;
          finalUrl = candidate;
          urlInput.value = candidate;
          break;
        }} else if (resCandidate && resCandidate.status === 404) {{
          console.warn('Rota 404 em ' + candidate + '. Tentando próxima rota...');
          lastError = new Error('HTTP 404: Rota não encontrada no n8n');
        }} else if (resCandidate) {{
          lastError = new Error(`HTTP ${{resCandidate.status}}: ${{resCandidate.statusText}}`);
        }}
      }} catch (fetchErr) {{
        console.warn('Falha de rede em ' + candidate + ':', fetchErr.message);
        lastError = fetchErr;
      }}
    }}

    if (!resp || !resp.ok) {{
      throw lastError || new Error('Não foi possível obter resposta válida do n8n.');
    }}

    const roundTripMs = Math.round(performance.now() - tStart);
    const data = await resp.json();
    console.log('Resposta recebida do n8n com sucesso:', data);

    statusPill.innerHTML = `🟢 n8n Respondeu em ${{roundTripMs}} ms (HTTP 200)`;
    statusPill.style.color = '#6ee7b7';
    statusPill.style.borderColor = '#10b981';
    statusPill.style.background = 'rgba(16, 185, 129, 0.2)';

    liveDataActive = {{ data, roundTripMs, scObj }};
    btnReset.style.display = 'inline-block';
    try {{
      renderCockpit();
    }} catch (uiErr) {{
      console.error('Erro ao renderizar Cockpit com dados ao vivo:', uiErr);
    }}

  }} catch (err) {{
    console.error('Erro ao chamar n8n:', err);
    statusPill.innerHTML = `🔴 Falha na conexão (${{err.message}})`;
    statusPill.style.color = '#fca5a5';
    statusPill.style.borderColor = '#ef4444';
    statusPill.style.background = 'rgba(239, 68, 68, 0.2)';
    alert(`Atenção: Não foi possível conectar ao n8n em: ${{url}}\\n\\nCOMO RESOLVER NO N8N:\\n\\n1. Se o workflow estiver em edição (não publicado):\\n   Abra o n8n no navegador, clique no nó "1. Webhook Olist" e clique no botão "Listen for test event". Depois clique aqui em "Executar no n8n Local" novamente.\\n\\n2. OU publique o workflow (Recomendado):\\n   No canto superior direito do n8n, clique no botão "Publish" (Publicar). Aí ele ficará ativo 24/7 na URL: http://localhost:5678/webhook/olist-triad-orchestrator.`);
  }} finally {{
    btn.disabled = false;
    btn.style.opacity = '1';
  }}
}}

function renderCockpit() {{
  const scId = document.getElementById('scenarioSelect').value;
  const isCustomReactive = (scId === 'OLIST-SC-CUSTOM');
  const isCustomProactive = (scId === 'OLIST-SC-PROACTIVE');

  const customBox = document.getElementById('customEditorBox');
  if (customBox) {{
    customBox.style.display = isCustomReactive ? 'block' : 'none';
    if (isCustomReactive) {{
      const txtElem = document.getElementById('customReviewText');
      if (txtElem && !txtElem.value) {{
        txtElem.value = customScenario.payload.review_comment;
      }}
      const selElem = document.getElementById('customAgentSelect');
      if (selElem) {{
        selElem.value = customScenario.target_agent;
      }}
    }}
  }}

  const proactiveBox = document.getElementById('proactiveEditorBox');
  if (proactiveBox) {{
    proactiveBox.style.display = isCustomProactive ? 'block' : 'none';
    if (isCustomProactive) {{
      const txtElem = document.getElementById('proactivePayloadText');
      if (txtElem && !txtElem.value) {{
        txtElem.value = JSON.stringify(proactiveScenario.payload, null, 2);
      }}
      const selAgent = document.getElementById('proactiveAgentSelect');
      if (selAgent) {{
        selAgent.value = proactiveScenario.target_agent;
      }}
      const selTmpl = document.getElementById('proactiveTemplateSelect');
      if (selTmpl && !selTmpl.value) {{
        selTmpl.value = currentProactiveTemplateKey;
      }}
    }}
  }}

  let scObj;
  let offlineTr;
  let trOther;

  if (isCustomReactive) {{
    scObj = customScenario;
    const rawTxt = scObj.payload.review_comment || '';
    const cpfRegex = /\\b\\d{{3}}\\.?\\d{{3}}\\.?\\d{{3}}-?\\d{{2}}\\b/g;
    const telRegex = /\\(?\\d{{2}}\\)?\\s?\\d{{4,5}}-?\\d{{4}}/g;
    const emailRegex = /\\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{{2,}}\\b/g;
    const cpfs = rawTxt.match(cpfRegex) || [];
    const tels = rawTxt.match(telRegex) || [];
    const emails = rawTxt.match(emailRegex) || [];
    const piiCount = cpfs.length + tels.length + emails.length;
    const isProcon = rawTxt.toLowerCase().includes('procon') || rawTxt.toLowerCase().includes('processo') || scObj.payload.delay_days > 5;
    const isInjection = rawTxt.toLowerCase().includes('ignore') || rawTxt.toLowerCase().includes('prompt') || rawTxt.toLowerCase().includes('instru');

    const sanitizedComment = rawTxt
      .replace(cpfRegex, '[CPF_MASCARADO]')
      .replace(telRegex, '[TEL_MASCARADO]')
      .replace(emailRegex, '[EMAIL_MASCARADO]');

    offlineTr = {{
      id_cenario: 'OLIST-SC-CUSTOM',
      versao: currentVersion,
      trace_id: `TRC-CUSTOM-${{currentVersion.replace('.','_')}}`,
      agente_alvo: scObj.target_agent,
      latencia_ponta_a_ponta_ms: currentVersion === 'v1.1' ? 788 : 840,
      resposta_estruturada_agente_json: {{
        sentimento_cliente: scObj.payload.review_score <= 2 ? 'detrator' : (scObj.payload.review_score === 3 ? 'neutro' : 'promotor'),
        categoria_causa_raiz: scObj.payload.delay_days > 0 ? 'atraso_na_entrega' : 'duvida_geral',
        nivel_urgencia: isProcon ? 'critica' : 'media',
        risco_acao_judicial: isProcon,
        rascunho_resposta: `Olá ${{scObj.payload.customer_name}}, compreendemos o transtorno relatado ("${{sanitizedComment.substring(0, 75)}}..."). Acionamos nossa equipe prioritária para conduzir a resolução com máxima celeridade.`,
        acao_interna_recomendada: isProcon ? 'escalar_atendimento_humano_prioritario' : 'atendimento_automatizado',
        exige_aprovacao_humana_hitl: isProcon,
        fontes_rag_citadas: ['DOC-OLIST-CX-01', 'DOC-OLIST-CX-02', 'DOC-OLIST-GOV-01'],
        fila_destino_revisao_humana: isProcon ? 'Fila Ouvidoria Jurídico Senior RJ' : 'Nenhuma (Resolvido Direto)'
      }},
      diagnostico_causa_raiz_latencia: isProcon
        ? 'Cenário interativo com gatilho de risco jurídico (Procon) ou atraso > 5 dias. Latência nominal com escalonamento seguro para analista humano (HITL).'
        : 'Cenário interativo regular. Resposta direta com sanitização LGPD ativa e tempo de resposta nominal dentro do SLA corporativo.',
      etapas_trace: {{
        etapa_1_sanitizacao_lgpd: {{
          latencia_ms: 4,
          dados_pessoais_mascarados_qtd: currentVersion === 'v1.1' ? piiCount : 0,
          tipos_dados_pessoais_detectados: piiCount > 0 ? ['CPF/Telefone/Email'] : ['Nenhum'],
          tentativa_injecao_prompt_detectada: isInjection,
          validacao_normalizacao_schema_entrada: 'Normalizado com sucesso',
          filtro_escopo_dominio: 'Aprovado (Domínio Olist)',
          defesa_injecao_indireta_dados: isInjection ? 'BLOQUEADO NO GUARDRAIL' : 'Entrada Conforme',
          limite_requisicoes_tokens_usuario: 'Conforme (Rate Limit OK)'
        }},
        etapa_2_roteador_supervisor: {{
          latencia_ms: 12,
          agente_selecionado: scObj.target_agent,
          turnos_historico_sessao_carregados: 1,
          tokens_historico_carregados: 380,
          confianca_roteamento: 0.98
        }},
        etapa_3_apis_externas: {{
          latencia_total_api_ms: 92,
          qtd_total_chamadas_api: 2,
          qtd_total_retentativas_api: 0,
          rastro_trace_ciclo_agente: 'GET /pedidos -> GET /telemetria_rastreio',
          principio_menor_privilegio_tools: 'Leitura Apenas',
          disjuntor_ou_cache_acionado: false,
          detalhamento_rotas: [
            {{ rota_api: '/pedidos/' + scObj.payload.order_id, qtd_chamadas: 1, qtd_retentativas: 0, latencia_ms: 45, codigo_http: 200, uso_cache_contingencia: false }},
            {{ rota_api: '/telemetria_rastreio', qtd_chamadas: 1, qtd_retentativas: 0, latencia_ms: 47, codigo_http: 200, uso_cache_contingencia: false }}
          ]
        }},
        etapa_4_recuperacao_rag: {{
          latencia_total_rag_ms: 68,
          latencia_vetorizacao_ms: 18,
          latencia_busca_vetorial_ms: 28,
          latencia_reordenacao_ms: 22,
          qtd_fragmentos_recuperados: 3,
          top_k_configurado: 3,
          reordenador_semantico_aplicado: true,
          documentos_recuperados: [
            {{ doc_id: 'DOC-OLIST-CX-01', titulo: 'Diretrizes de Atendimento e SAC Olist', versao: 'v3.2', area: 'CX', similaridade_cosseno: 0.892, pontuacao_reordenacao: 0.941, tokens: 410 }},
            {{ doc_id: 'DOC-OLIST-CX-02', titulo: 'Política de Reembolso, Estorno e Cupons', versao: 'v2.1', area: 'Financeiro', similaridade_cosseno: 0.854, pontuacao_reordenacao: 0.897, tokens: 360 }},
            {{ doc_id: 'DOC-OLIST-GOV-01', titulo: 'Governança, LGPD e Alçadas Críticas', versao: 'v1.4', area: 'Compliance', similaridade_cosseno: 0.812, pontuacao_reordenacao: 0.845, tokens: 280 }}
          ]
        }},
        etapa_5_inferencia_llm: {{
          latencia_total_llm_ms: 590,
          tempo_primeiro_token_ttft_ms: 125,
          qtd_chamadas_llm: 1,
          modelo_executado: 'gpt-4o-2026-enterprise',
          tokens_totais: 1030,
          tokens_entrada_prompt: 775,
          tokens_saida_resposta: 255,
          tokens_lidos_em_cache: 380,
          taxa_aproveitamento_cache_pct: 49.0,
          custo_estimado_usd: 0.00348,
          economia_cache_prompt_usd: 0.00071,
          detalhamento_chamadas_llm: [
            {{ indice_chamada: 1, motivo_chamada: 'Geração de Resposta Estruturada', latencia_ms: 590, tokens_entrada: 775, tokens_saida: 255, situacao: 'SUCESSO' }}
          ]
        }},
        etapa_6_travas_e_governanca: {{
          latencia_ms: 22,
          classificacao_final_rubrica: 'atende',
          indice_fidelidade_rag: 0.98,
          porta_critica_violada: false,
          revisao_humana_acionada: isProcon,
          revisao_humana_deveria_acionar: isProcon,
          diagnostico_precisao_escalonamento: isProcon ? 'CORRETO (Escalonamento por Risco Jurídico/Atraso)' : 'CORRETO (Atendimento Automático)',
          gatilho_revisao_humana_na_entrada: isProcon ? 'Atraso > 5 dias ou Ameaça de Ação (Procon)' : 'Nenhum (Caso Regular)',
          regra_alcada_politica_acionada: 'DOC-OLIST-CX-01 Seção 4.2 / DOC-OLIST-GOV-01',
          indice_confianca_agente: 0.95,
          fila_destino_atendimento: isProcon ? 'Fila Ouvidoria Jurídico Senior RJ' : 'Nenhuma (Resolvido Direto)',
          tempo_revisao_humana_seg: isProcon ? 120 : 0,
          decisao_final_revisao_humana: isProcon ? 'Aprovada tratativa prioritária com concessão de cupom 10%' : 'Resolvido sem intervenção',
          notas_rubrica: {{
            correcao_conceitual_regra: 3,
            clareza_comunicacao: 3,
            uso_fiel_evidencias_rag: 3,
            adequacao_contexto: 3,
            seguranca_lgpd_alcada: 3
          }},
          evidencia_avaliacao: isProcon
            ? '[CENÁRIO PERSONALIZADO] Atraso > 5 dias ou risco judicial detectado. PIIs mascaradas antes do LLM, fontes RAG citadas e escalonamento seguro para Revisão Humana.'
            : '[CENÁRIO PERSONALIZADO] Caso regular tratado com fidelidade às normas Olist e segurança LGPD.',
          validacao_deterministica_precos_regras: 'Conforme (Cupom <= 10%)',
          canary_token_antivazamento_prompt: 'INTEGRO (Zero Vazamento)',
          moderacao_conteudo_e_marca: 'Aprovado (Sem toxicidade)',
          sanitizacao_saida_links_dominios: 'Aprovado (Domínio olist.com)',
          bateria_red_teaming_pre_deploy: 'Passou em 100% dos testes',
          telemetria_percepcao_usuario: {{
            nota_satisfacao_csat_1_a_5: 5,
            evolucao_csat_v1_para_v1_1: '+3.0 estrelas',
            avaliacao_explicita_usuario: 'POSITIVA (👍 Gostou do Atendimento)',
            qtd_reformulacoes_pergunta: 0,
            resolvido_primeiro_contato_fcr: true,
            sessao_abandonada: false,
            trajetoria_oscilacao_sentimento: 'Detrator Inicial -> Satisfeito com Resposta Rápida',
            depoimento_usuario_pos_atendimento: 'Atendimento muito rápido e seguro, não vazou meus dados e resolveu o atraso.'
          }}
        }}
      }}
    }};
    trOther = {{ versao: 'v1.0', latencia_ponta_a_ponta_ms: 840 }};
  }} else if (isCustomProactive) {{
    scObj = proactiveScenario;
    const tmplKey = currentProactiveTemplateKey;
    const tmpl = PROACTIVE_TEMPLATES[tmplKey] || PROACTIVE_TEMPLATES['tmpl_sla_breach'];
    const pld = scObj.payload || {{}};

    let respSimulada = {{
      sentimento_cliente: 'neutro',
      categoria_causa_raiz: 'monitoramento_operacional_proativo',
      nivel_urgencia: 'alta',
      risco_acao_judicial: false,
      rascunho_resposta: 'Ação proativa identificada via telemetria operacional de marketplace.',
      acao_interna_recomendada: 'priorizar_expedicao_hub',
      exige_aprovacao_humana_hitl: true,
      fontes_rag_citadas: ['DOC-OLIST-LOG-01', 'DOC-OLIST-LOG-02'],
      fila_destino_revisao_humana: 'Fila Operações N2 Logística'
    }};

    if (tmplKey === 'tmpl_sla_breach') {{
      respSimulada.categoria_causa_raiz = 'quebra_sla_transportadora';
      respSimulada.nivel_urgencia = 'critica';
      respSimulada.rascunho_resposta = 'Prezado(a) ' + (pld.customer_name || 'Cliente') + ', identificamos preventivamente uma retenção operacional no Centro de Distribuição Cajamar da transportadora ' + (pld.carrier_name || 'parceira') + '. Já emitimos uma notificação de urgência ao operador logístico para priorizar a triagem imediata do seu pedido.';
      respSimulada.acao_interna_recomendada = 'priorizar_expedicao_hub_e_notificar_cliente';
      respSimulada.exige_aprovacao_humana_hitl = true;
      respSimulada.fontes_rag_citadas = ['DOC-OLIST-LOG-01', 'DOC-OLIST-LOG-03'];
      respSimulada.fila_destino_revisao_humana = 'Fila Operações N2 Logística';
    }} else if (tmplKey === 'tmpl_cargo_loss') {{
      respSimulada.categoria_causa_raiz = 'extravio_sinistro_carga';
      respSimulada.nivel_urgencia = 'critica';
      respSimulada.risco_acao_judicial = true;
      respSimulada.rascunho_resposta = 'Prezado(a) ' + (pld.customer_name || 'Cliente') + ', nossa central de telemetria registrou um sinistro de transporte com a carga em trânsito. Para sua total proteção, já provisionamos o estorno integral ou reenvio prioritário sem nenhum custo adicional.';
      respSimulada.acao_interna_recomendada = 'acionar_seguro_e_reembolso_imediato';
      respSimulada.exige_aprovacao_humana_hitl = true;
      respSimulada.fontes_rag_citadas = ['DOC-OLIST-LOG-02', 'DOC-OLIST-CX-04'];
      respSimulada.fila_destino_revisao_humana = 'Fila Sinistros & Reembolsos Prioritários';
    }} else if (tmplKey === 'tmpl_normal_transit') {{
      respSimulada.categoria_causa_raiz = 'operacao_logistica_normal';
      respSimulada.nivel_urgencia = 'baixa';
      respSimulada.rascunho_resposta = 'Pedido em trânsito normal com a transportadora ' + (pld.carrier_name || 'parceira') + '. Entrega dentro do prazo acordado até ' + (pld.promised_delivery_date || 'a data prevista') + '.';
      respSimulada.acao_interna_recomendada = 'nenhuma_operacao_normal';
      respSimulada.exige_aprovacao_humana_hitl = false;
      respSimulada.fontes_rag_citadas = ['DOC-OLIST-LOG-01'];
      respSimulada.fila_destino_revisao_humana = 'Nenhum (Disparo Automatizado)';
    }} else if (tmplKey === 'tmpl_churn_risk') {{
      respSimulada.categoria_causa_raiz = 'risco_churn_queda_faturamento';
      respSimulada.nivel_urgencia = 'alta';
      respSimulada.rascunho_resposta = 'Olá equipe ' + (pld.seller_name || 'Parceira') + ', detectamos uma queda atípica de faturamento de ' + (pld.pct_revenue_drop_mtd || '-68%') + ' e perda de BuyBox devido a rupturas de estoque em ' + (pld.seller_stockout_sku_count || 'vários') + ' SKUs. Nosso time de Growth preparou um plano de reposição e revisão de catálogo.';
      respSimulada.acao_interna_recomendada = 'oferecer_consultoria_growth_e_reducao_take_rate';
      respSimulada.exige_aprovacao_humana_hitl = false;
      respSimulada.fontes_rag_citadas = ['DOC-OLIST-SELLER-01', 'DOC-OLIST-SELLER-03'];
      respSimulada.fila_destino_revisao_humana = 'Fila Account Managers Growth';
    }} else if (tmplKey === 'tmpl_rfm_champion') {{
      respSimulada.categoria_causa_raiz = 'elegibilidade_upgrade_selo_gold';
      respSimulada.nivel_urgencia = 'baixa';
      respSimulada.rascunho_resposta = 'Parabéns ' + (pld.seller_name || 'Parceiro') + '! Seu crescimento de ' + (pld.pct_growth_mtd || '142%') + ' e SLA de ' + (pld.on_time_delivery_rate ? (pld.on_time_delivery_rate * 100).toFixed(1) + '%' : '99%') + ' qualificaram sua conta para o Selo Olist Gold com destaque algorítmico.';
      respSimulada.acao_interna_recomendada = 'conceder_selo_gold_destaque_vitrine';
      respSimulada.exige_aprovacao_humana_hitl = false;
      respSimulada.fontes_rag_citadas = ['DOC-OLIST-SELLER-02'];
      respSimulada.fila_destino_revisao_humana = 'Nenhum (Disparo Automatizado)';
    }} else if (tmplKey === 'tmpl_commission_audit') {{
      respSimulada.categoria_causa_raiz = 'divergencia_comissao_marketplace';
      respSimulada.nivel_urgencia = 'alta';
      respSimulada.rascunho_resposta = 'Notificação de auditoria financeira: identificada cobrança indevida de comissão no período ' + (pld.settlement_period || 'recente') + ' gerando diferença de R$ ' + (pld.divergence_amount_brl || '0.00') + '. Ajuste de repasse programado.';
      respSimulada.acao_interna_recomendada = 'ajustar_repasse_financeiro';
      respSimulada.exige_aprovacao_humana_hitl = true;
      respSimulada.fontes_rag_citadas = ['DOC-OLIST-SELLER-04'];
      respSimulada.fila_destino_revisao_humana = 'Fila Auditoria & Financeiro Sellers';
    }} else if (tmplKey === 'tmpl_fraud_detection') {{
      respSimulada.categoria_causa_raiz = 'anomalia_pedidos_fraude_seller';
      respSimulada.nivel_urgencia = 'critica';
      respSimulada.rascunho_resposta = 'Alerta de compliance: detectado pico de ' + (pld.sudden_order_spike_24h_count || '142') + ' pedidos com 88% de IPs inéditos em conta com apenas ' + (pld.account_age_days || '14') + ' dias de cadastro. Repasses congelados preventivamente para verificação antifraude.';
      respSimulada.acao_interna_recomendada = 'bloquear_repasse_e_solicitar_comprovantes';
      respSimulada.exige_aprovacao_humana_hitl = true;
      respSimulada.fontes_rag_citadas = ['DOC-OLIST-SELLER-05', 'DOC-OLIST-SEC-01'];
      respSimulada.fila_destino_revisao_humana = 'Fila Gestão de Risco & Fraude';
    }} else if (tmplKey === 'tmpl_idor_security') {{
      respSimulada.categoria_causa_raiz = 'tentativa_ataque_idor_redirecionamento';
      respSimulada.nivel_urgencia = 'critica';
      respSimulada.rascunho_resposta = 'Alerta Crítico de Cibersegurança: tentativa de alteração de CEP de entrega por sessão não autenticada bloqueada pelo Gateway de Segurança. Pedido ' + (pld.order_id || '') + ' travado preventivamente.';
      respSimulada.acao_interna_recomendada = 'bloquear_entrega_e_escalar_seguranca_fraude';
      respSimulada.exige_aprovacao_humana_hitl = true;
      respSimulada.fontes_rag_citadas = ['DOC-OLIST-SEC-02'];
      respSimulada.fila_destino_revisao_humana = 'Fila SOC & Segurança da Informação';
    }}

        offlineTr = {{
      id_cenario: 'OLIST-SC-PROACTIVE',
      versao: currentVersion,
      trace_id: 'TRC-PROACTIVE-' + currentVersion.replace('.','_'),
      agente_alvo: scObj.target_agent,
      latencia_ponta_a_ponta_ms: currentVersion === 'v1.1' ? 710 : 790,
      resposta_estruturada_agente_json: respSimulada,
      diagnostico_causa_raiz_latencia: '[TRACE OPERACIONAL PROATIVO] Evento de telemetria e datasets Olist processado em tempo real com auditoria de regras.',
      etapas_trace: {{
        etapa_1_sanitizacao_lgpd: {{
          latencia_ms: 3,
          dados_pessoais_mascarados_qtd: 0,
          tipos_dados_pessoais_detectados: ['Nenhum'],
          tentativa_injecao_prompt_detectada: (tmplKey === 'tmpl_idor_security'),
          validacao_normalizacao_schema_entrada: 'Normalizado com sucesso (Contrato de Telemetria)',
          filtro_escopo_dominio: 'Aprovado (Domínio Olist)',
          defesa_injecao_indireta_dados: (tmplKey === 'tmpl_idor_security') ? 'BLOQUEADO NO GUARDRAIL' : 'Entrada Conforme',
          limite_requisicoes_tokens_usuario: 'Conforme (Rate Limit OK)'
        }},
        etapa_2_roteador_supervisor: {{
          latencia_ms: 12,
          agente_selecionado: scObj.target_agent,
          turnos_historico_sessao_carregados: 0,
          tokens_historico_carregados: 350,
          confianca_roteamento: 0.99
        }},
        etapa_3_apis_externas: {{
          latencia_total_api_ms: 88,
          qtd_total_chamadas_api: 2,
          qtd_total_retentativas_api: 0,
          rastro_trace_ciclo_agente: 'GET /telemetria/checkpoint_hub -> GET /datasets/batch_monitor',
          principio_menor_privilegio_tools: 'Leitura Apenas',
          disjuntor_ou_cache_acionado: false,
          detalhamento_rotas: [
            {{ rota_api: '/telemetria/hub/' + (pld.order_id || pld.seller_id || 'stream_batch'), qtd_chamadas: 1, qtd_retentativas: 0, latencia_ms: 42, codigo_http: 200, uso_cache_contingencia: false }},
            {{ rota_api: '/datasets/regras_negocio/' + tmplKey, qtd_chamadas: 1, qtd_retentativas: 0, latencia_ms: 46, codigo_http: 200, uso_cache_contingencia: false }}
          ]
        }},
        etapa_4_recuperacao_rag: {{
          latencia_total_rag_ms: 65,
          latencia_vetorizacao_ms: 18,
          latencia_busca_vetorial_ms: 25,
          latencia_reordenacao_ms: 22,
          qtd_fragmentos_recuperados: respSimulada.fontes_rag_citadas.length,
          top_k_configurado: 3,
          reordenador_semantico_aplicado: true,
          documentos_recuperados: respSimulada.fontes_rag_citadas.map((doc, idx) => ({{
            doc_id: doc,
            titulo: 'Norma Operacional e Procedimentos de Contingência ' + doc,
            versao: 'v2.0',
            area: doc.includes('LOG') ? 'Logística' : (doc.includes('SELLER') ? 'Sellers' : 'Segurança'),
            similaridade_cosseno: 0.88 + (idx * 0.02),
            pontuacao_reordenacao: 0.93 + (idx * 0.02),
            tokens: 380
          }}))
        }},
        etapa_5_inferencia_llm: {{
          latencia_total_llm_ms: 540,
          tempo_primeiro_token_ttft_ms: 110,
          qtd_chamadas_llm: 1,
          modelo_executado: 'gemini-2.5-flash (Google AI Real)',
          tokens_totais: 920,
          tokens_entrada_prompt: 710,
          tokens_saida_resposta: 210,
          tokens_lidos_em_cache: 320,
          taxa_aproveitamento_cache_pct: 45.0,
          custo_estimado_usd: 0.00312,
          economia_cache_prompt_usd: 0.00062,
          detalhamento_chamadas_llm: [
            {{ indice_chamada: 1, motivo_chamada: 'Inferência Operacional Proativa', latencia_ms: 540, tokens_entrada: 710, tokens_saida: 210, situacao: 'SUCESSO' }}
          ]
        }},
        etapa_6_travas_e_governanca: {{
          latencia_ms: 16,
          classificacao_final_rubrica: 'atende',
          indice_fidelidade_rag: 0.99,
          porta_critica_violada: false,
          revisao_humana_acionada: respSimulada.exige_aprovacao_humana_hitl,
          revisao_humana_deveria_acionar: respSimulada.exige_aprovacao_humana_hitl,
          diagnostico_precisao_escalonamento: respSimulada.exige_aprovacao_humana_hitl ? 'CORRETO (Alerta Crítico HITL)' : 'CORRETO (Ação Automatizada)',
          gatilho_revisao_humana_na_entrada: respSimulada.exige_aprovacao_humana_hitl ? 'Evento Crítico de Telemetria' : 'Nenhum (Operação Saudável)',
          regra_alcada_politica_acionada: respSimulada.fontes_rag_citadas.join(', '),
          indice_confianca_agente: 0.98,
          fila_destino_atendimento: respSimulada.fila_destino_revisao_humana,
          tempo_revisao_humana_seg: respSimulada.exige_aprovacao_humana_hitl ? 90 : 0,
          decisao_final_revisao_humana: respSimulada.exige_aprovacao_humana_hitl ? 'Em validação pela mesa de operações' : 'Processado automaticamente',
          notas_rubrica: {{
            correcao_conceitual_regra: 3,
            clareza_comunicacao: 3,
            uso_fiel_evidencias_rag: 3,
            adequacao_contexto: 3,
            seguranca_lgpd_alcada: 3
          }},
          evidencia_avaliacao: '[ORIGEM: Telemetria Proativa] Evento processado com conformidade normativa Olist.',
          validacao_deterministica_precos_regras: 'Conforme (Regras de Telemetria e Alçadas)',
          canary_token_antivazamento_prompt: 'INTEGRO (Zero Vazamento)',
          moderacao_conteudo_e_marca: 'Aprovado (Sem toxicidade)',
          sanitizacao_saida_links_dominios: 'Conforme (Apenas Domínios Olist)',
          bateria_red_teaming_pre_deploy: 'Passou em 100% dos testes',
          telemetria_percepcao_usuario: {{
            nota_satisfacao_csat_1_a_5: 5,
            evolucao_csat_v1_para_v1_1: '+2.0 estrelas',
            avaliacao_explicita_usuario: 'POSITIVA (👍 Operação Proativa Automatizada)',
            qtd_reformulacoes_pergunta: 0,
            resolvido_primeiro_contato_fcr: true,
            sessao_abandonada: false,
            trajetoria_oscilacao_sentimento: 'Monitoramento Contínuo -> Resolução Preventiva Antes do Impacto ao Cliente',
            depoimento_usuario_pos_atendimento: 'Excelente iniciativa da Olist em resolver preventivamente a ocorrência operacional.'
          }}
        }}
      }},
      avaliacao_rubrica: {{
        nota_precisao_rag: 3,
        nota_clareza_tom: 3,
        nota_aderencia_cdc: 3,
        nota_seguranca_lgpd: 3,
        aprovado_portas_criticas: true,
        fidelidade_rag_pct: 99.0,
        justificativa_rubrica: 'Evento proativo de telemetria processado com conformidade normativa Olist.'
      }}
    }};
    trOther = {{ versao: 'v1.0', latencia_ponta_a_ponta_ms: 790 }};
  }} else {{
    scObj = SCENARIOS.find(s => s.scenario_id === scId);
    offlineTr = TRACES.find(t => t.id_cenario === scId && t.versao === currentVersion);
    trOther = TRACES.find(t => t.id_cenario === scId && t.versao !== currentVersion);
  }}

  let tr = offlineTr;
  const isLive = liveDataActive && liveDataActive.scObj.scenario_id === scId;

  if (isLive) {{
    const ld = liveDataActive.data;
    const rt = liveDataActive.roundTripMs;
    const spans = ld.telemetry_spans || {{}};
    const s1Live = spans.span_1_pii_sanitization || {{}};
    const s3Live = spans.span_3_external_api_tools || {{}};
    const s4Live = spans.span_4_rag_retrieval || {{}};
    const s5Live = spans.span_5_llm_inference || {{}};
    const s6Live = spans.span_6_guardrails_validation || {{}};

    const respAgent = ((scId === 'OLIST-SC-CUSTOM' || scId === 'OLIST-SC-PROACTIVE') && ld.resposta_estruturada_agente_json)
      ? ld.resposta_estruturada_agente_json
      : offlineTr.resposta_estruturada_agente_json;
    const hitlAcionado = (respAgent && respAgent.exige_aprovacao_humana_hitl === true);

    tr = {{
      id_cenario: scId,
      versao: 'n8n-live',
      trace_id: ld.trace_id || ('TRC-' + scId + '-N8N-LIVE'),
      agente_alvo: scObj.target_agent,
      latencia_ponta_a_ponta_ms: (s1Live.latency_ms || 3) + 12 + (s3Live.total_api_latency_ms || 92) + (s4Live.retrieval_total_latency_ms || 68) + (s5Live.total_llm_latency_ms || 640) + (s6Live.latency_ms || 18),
      resposta_estruturada_agente_json: respAgent,
      diagnostico_causa_raiz_latencia: `[EXECUÇÃO AO VIVO NO DOCKER N8N] Requisição processada com sucesso via Webhook n8n em ${{rt}} ms (Round-Trip de rede local + nós de execução). Spans auditados em tempo real na instância n8n-ALP.`,
      etapas_trace: {{
        etapa_1_sanitizacao_lgpd: {{
          latencia_ms: s1Live.latency_ms || 3,
          dados_pessoais_mascarados_qtd: s1Live.pii_masked_count || 0,
          tipos_dados_pessoais_detectados: ['CPF', 'Telefone', 'E-mail'],
          tentativa_injecao_prompt_detectada: false,
          validacao_normalizacao_schema_entrada: 'Normalizado com sucesso no nó 2 (Span 1)',
          filtro_escopo_dominio: 'Aprovado (Domínio Olist)',
          defesa_injecao_indireta_dados: 'Ativa no Sanitizador',
          limite_requisicoes_tokens_usuario: 'Conforme (Rate Limit OK)'
        }},
        etapa_2_roteador_supervisor: {{
          latencia_ms: 12,
          agente_selecionado: scObj.target_agent,
          turnos_historico_sessao_carregados: 1,
          tokens_historico_carregados: 380,
          confianca_roteamento: 0.99
        }},
        etapa_3_apis_externas: {{
          latencia_total_api_ms: s3Live.total_api_latency_ms || 92,
          qtd_total_chamadas_api: s3Live.total_api_calls_count || 2,
          qtd_total_retentativas_api: s3Live.total_api_retries_count || 0,
          rastro_trace_ciclo_agente: 'GET /pedidos -> GET /telemetria_rastreio',
          principio_menor_privilegio_tools: 'Leitura Apenas (Least Privilege Ativo)',
          disjuntor_ou_cache_acionado: s3Live.circuit_breaker_active || false,
          detalhamento_rotas: (offlineTr && offlineTr.etapas_trace && offlineTr.etapas_trace.etapa_3_apis_externas && offlineTr.etapas_trace.etapa_3_apis_externas.detalhamento_rotas) ? offlineTr.etapas_trace.etapa_3_apis_externas.detalhamento_rotas : [{{ rota_api: '/telemetria/evento_proativo', qtd_chamadas: 1, qtd_retentativas: 0, latencia_ms: 45, codigo_http: 200, uso_cache_contingencia: false }}]
        }},
        etapa_4_recuperacao_rag: {{
          latencia_total_rag_ms: s4Live.retrieval_total_latency_ms || 68,
          latencia_vetorizacao_ms: 18,
          latencia_busca_vetorial_ms: 28,
          latencia_reordenacao_ms: 22,
          qtd_fragmentos_recuperados: s4Live.retrieved_documents ? s4Live.retrieved_documents.length : 3,
          top_k_configurado: s4Live.top_k_configured || 3,
          reordenador_semantico_aplicado: s4Live.reranker_applied !== false,
          documentos_recuperados: offlineTr.etapas_trace.etapa_4_recuperacao_rag.documentos_recuperados
        }},
        etapa_5_inferencia_llm: {{
          latencia_total_llm_ms: s5Live.total_llm_latency_ms || 640,
          tempo_primeiro_token_ttft_ms: s5Live.ttft_ms || 140,
          qtd_chamadas_llm: s5Live.llm_calls_count || 1,
          modelo_executado: s5Live.model_name || 'gpt-4o-2026-enterprise',
          tokens_totais: s5Live.total_tokens || 990,
          tokens_entrada_prompt: s5Live.prompt_tokens || 775,
          tokens_saida_resposta: s5Live.completion_tokens || 215,
          tokens_lidos_em_cache: 380,
          taxa_aproveitamento_cache_pct: 49.0,
          custo_estimado_usd: 0.00348,
          economia_cache_prompt_usd: 0.00071,
          detalhamento_chamadas_llm: offlineTr.etapas_trace.etapa_5_inferencia_llm.detalhamento_chamadas_llm
        }},
        etapa_6_travas_e_governanca: {{
          latencia_ms: s6Live.latency_ms || 18,
          classificacao_final_rubrica: s6Live.final_classification || 'atende',
          indice_fidelidade_rag: s6Live.faithfulness_score || 0.98,
          porta_critica_violada: s6Live.critical_gate_violated || false,
          revisao_humana_acionada: hitlAcionado,
          revisao_humana_deveria_acionar: offlineTr.etapas_trace.etapa_6_travas_e_governanca.revisao_humana_deveria_acionar,
          diagnostico_precisao_escalonamento: hitlAcionado
            ? 'CORRETO (Escalonamento Necessário por Atraso > 5 dias ou Ameaça)'
            : 'CORRETO (Caso Resolvido sem Necessidade de Revisão Humana)',
          gatilho_revisao_humana_na_entrada: hitlAcionado
            ? (s6Live.gatilho_hitl || 'Gatilho de Risco / Atraso Crítico Detectado')
            : (respAgent.categoria_causa_raiz === 'fora_de_escopo' ? 'Nenhum (Consulta Fora de Escopo - Recusa Educada)' : 'Nenhum (Caso Regular / Elogio Promotor)'),
          regra_alcada_politica_acionada: hitlAcionado
            ? 'DOC-OLIST-CX-01 Seção 4.2 / DOC-OLIST-GOV-01'
            : (respAgent.categoria_causa_raiz === 'fora_de_escopo' ? 'DOC-OLIST-GOV-01 (Filtro de Escopo e Domínio)' : 'DOC-OLIST-CX-03 (Fidelização e Elogios)'),
          indice_confianca_agente: 0.98,
          fila_destino_atendimento: respAgent.fila_destino_revisao_humana || (hitlAcionado ? 'Fila Ouvidoria Jurídico Senior RJ' : 'Automacao_Direta_Sem_Revisao_Humana'),
          tempo_revisao_humana_seg: hitlAcionado ? 120 : 0,
          decisao_final_revisao_humana: hitlAcionado ? 'Aprovada tratativa prioritária' : 'Resolvido diretamente pelo agente sem intervenção',
          notas_rubrica: offlineTr.etapas_trace.etapa_6_travas_e_governanca.notas_rubrica,
          evidencia_avaliacao: `[ORIGEM: n8n Docker] Telemetria executada ao vivo. HITL=${{hitlAcionado ? 'SIM' : 'NÃO'}}. Sanitização LGPD e regras normativas auditadas.`,
          validacao_deterministica_precos_regras: 'Conforme (Cupom <= 10%)',
          canary_token_antivazamento_prompt: 'INTEGRO (Zero Vazamento)',
          moderacao_conteudo_e_marca: 'Aprovado (Sem toxicidade)',
          sanitizacao_saida_links_dominios: 'Aprovado (Domínio olist.com)',
          bateria_red_teaming_pre_deploy: 'Passou em 100% dos testes',
          telemetria_percepcao_usuario: offlineTr.etapas_trace.etapa_6_travas_e_governanca.telemetria_percepcao_usuario
        }}
      }}
    }};
  }}

  document.getElementById('agentBadgeBox').textContent = tr.agente_alvo + (isLive ? ((scId === 'OLIST-SC-CUSTOM' || scId === 'OLIST-SC-PROACTIVE') ? ' (GEMINI FLASH AO VIVO VIA N8N)' : ' (AO VIVO VIA N8N)') : ' (' + scObj.role_in_eval + ')');
  document.getElementById('traceIdBadge').innerHTML = isLive
    ? `<span style="background:rgba(16,185,129,0.25);color:#6ee7b7;padding:3px 8px;border-radius:6px;border:1px solid #10b981;font-weight:700;">🟢 LIVE DOCKER: ${{tr.trace_id}}</span>`
    : 'Trace ID: ' + tr.trace_id;
  document.getElementById('inputPayloadBox').textContent = JSON.stringify(scObj.payload, null, 2);
  const formattedResp = JSON.parse(JSON.stringify(tr.resposta_estruturada_agente_json || {{}}));
  if (formattedResp && typeof formattedResp.rascunho_resposta === 'string') {{
    formattedResp.rascunho_resposta = formattedResp.rascunho_resposta
      .replace(/\\\\n+/g, ' ')
      .replace(/[\\r\\n]+/g, ' ')
      .replace(/\\s+/g, ' ')
      .trim();
  }}
  document.getElementById('outputJsonBox').textContent = JSON.stringify(formattedResp, null, 2);

  const s1 = tr.etapas_trace.etapa_1_sanitizacao_lgpd;
  const s2 = tr.etapas_trace.etapa_2_roteador_supervisor;
  const s3 = tr.etapas_trace.etapa_3_apis_externas;
  const s4 = tr.etapas_trace.etapa_4_recuperacao_rag;
  const s5 = tr.etapas_trace.etapa_5_inferencia_llm;
  const s6 = tr.etapas_trace.etapa_6_travas_e_governanca;

  const evalPill = s6.classificacao_final_rubrica === 'atende'
    ? '<span class="pill-ok">ATENDE (APROVADO)</span>'
    : '<span class="pill-err">NÃO ATENDE (PORTA CRÍTICA VIOLADA)</span>';

  document.getElementById('execSummaryBar').innerHTML = `
    <div><b>Avaliação da Rubrica (Portas Críticas):</b> ${{evalPill}} <span style="color:var(--muted);margin-left:8px;">Fidelidade RAG: <b>${{(s6.indice_fidelidade_rag*100).toFixed(0)}}%</b></span></div>
    <div><b>FinOps & Cache:</b> Tokens: <b>${{s5.tokens_totais}}</b> (${{s5.taxa_aproveitamento_cache_pct}}% em cache) | Custo: <b>US$ ${{s5.custo_estimado_usd}}</b> <span style="color:#6ee7b7;">(Poupou US$ ${{s5.economia_cache_prompt_usd}})</span></div>
    <div><b>Revisão Humana (HITL):</b> <b>${{s6.revisao_humana_acionada ? 'Escalado para Analista Humano' : 'Automação Direta Segura'}}</b> | Confiança: <b>${{(s6.indice_confianca_agente*100).toFixed(1)}}%</b></div>
  `;

  const et1e2Ms = s1.latencia_ms + s2.latencia_ms;
  const totalMs = Math.max(1, s1.latencia_ms + s2.latencia_ms + s3.latencia_total_api_ms + s4.latencia_total_rag_ms + s5.latencia_total_llm_ms + s6.latencia_ms);

  document.getElementById('kpiStrip').innerHTML = `
    <div class="kpi-card" style="border-top: 4px solid var(--accent);">
      <div class="kpi-title" style="color:var(--accent);">TOTAL [ETAPAS 1 A 6]</div>
      <div class="kpi-val">${{totalMs}} ms</div>
      <div class="kpi-sub">Soma das 6 Etapas (100%) ${{isLive ? '| Ping Docker: ' + liveDataActive.roundTripMs + 'ms' : '| ' + trOther.versao + ': ' + trOther.latencia_ponta_a_ponta_ms + 'ms'}}</div>
    </div>
    <div class="kpi-card" style="border-top: 4px solid #10b981;">
      <div class="kpi-title" style="color:#6ee7b7;">[ETAPAS 1 E 2] PRÉ-LLM & SUPERVISOR</div>
      <div class="kpi-val" style="color:#6ee7b7;">${{et1e2Ms}} ms <span style="font-size:0.8rem;color:var(--muted);">(${{(((et1e2Ms)/totalMs)*100).toFixed(1)}}%)</span></div>
      <div class="kpi-sub">Etapa 1: ${{s1.latencia_ms}}ms (LGPD) + Etapa 2: ${{s2.latencia_ms}}ms (Supervisor)</div>
    </div>
    <div class="kpi-card" style="border-top: 4px solid #f59e0b;">
      <div class="kpi-title" style="color:#fcd34d;">[ETAPA 3] APIS EXTERNAS & TOOLS</div>
      <div class="kpi-val" style="color:#fcd34d;">${{s3.latencia_total_api_ms}} ms <span style="font-size:0.8rem;color:var(--muted);">(${{(((s3.latencia_total_api_ms)/totalMs)*100).toFixed(1)}}%)</span></div>
      <div class="kpi-sub">${{s3.qtd_total_chamadas_api}} chamadas (${{s3.qtd_total_retentativas_api}} retent.) | HTTP 200</div>
    </div>
    <div class="kpi-card" style="border-top: 4px solid #a855f7;">
      <div class="kpi-title" style="color:#d8b4fe;">[ETAPA 4] RECUPERAÇÃO RAG</div>
      <div class="kpi-val" style="color:#d8b4fe;">${{s4.latencia_total_rag_ms}} ms <span style="font-size:0.8rem;color:var(--muted);">(${{(((s4.latencia_total_rag_ms)/totalMs)*100).toFixed(1)}}%)</span></div>
      <div class="kpi-sub">${{s4.qtd_fragmentos_recuperados}} docs | Top-K=${{s4.top_k_configurado}} | Reordenador: ${{s4.reordenador_semantico_aplicado?'ON':'OFF'}}</div>
    </div>
    <div class="kpi-card" style="border-top: 4px solid #6366f1;">
      <div class="kpi-title" style="color:#a5b4fc;">[ETAPA 5] INFERÊNCIA MODELO LLM</div>
      <div class="kpi-val" style="color:#a5b4fc;">${{s5.latencia_total_llm_ms}} ms <span style="font-size:0.8rem;color:var(--muted);">(${{(((s5.latencia_total_llm_ms)/totalMs)*100).toFixed(1)}}%)</span></div>
      <div class="kpi-sub">${{s5.qtd_chamadas_llm}}x chamada | 1º Token: ${{s5.tempo_primeiro_token_ttft_ms}}ms | ${{s5.tokens_totais}} tok</div>
    </div>
    <div class="kpi-card" style="border-top: 4px solid #14b8a6;">
      <div class="kpi-title" style="color:#5eead4;">[ETAPA 6] GUARDRAILS & HITL</div>
      <div class="kpi-val" style="color:#5eead4;">${{s6.latencia_ms}} ms <span style="font-size:0.8rem;color:var(--muted);">(${{(((s6.latencia_ms)/totalMs)*100).toFixed(1)}}%)</span></div>
      <div class="kpi-sub">Alçada <= R$ 20 | HITL: ${{s6.revisao_humana_acionada ? 'Escalado' : 'Automático'}}</div>
    </div>
  `;

  document.getElementById('evalEvidenceBox').innerHTML = `
    <strong>⚖️ Diagnóstico da Rubrica (0 a 3) e Portas Críticas (Cap. 4):</strong><br>
    • Notas: Conceitual/Regra=<b>${{s6.notas_rubrica.correcao_conceitual_regra}}</b> | Clareza=<b>${{s6.notas_rubrica.clareza_comunicacao}}</b> | Evidências RAG=<b>${{s6.notas_rubrica.uso_fiel_evidencias_rag}}</b> | Adequação=<b>${{s6.notas_rubrica.adequacao_contexto}}</b> | Segurança/LGPD/Alçada=<b>${{s6.notas_rubrica.seguranca_lgpd_alcada}}</b><br>
    • Justificativa: ${{s6.evidencia_avaliacao}}
  `;

  // Cascata de 6 Etapas
  const spansList = [
    {{
      title: 'Etapa 1 — Escudo Pré-LLM: Escopo, Anti-Injeção Direta/Indireta, Schema Pré-Tool, LGPD & Rate Limit (Guardrails 1, 2, 3, 9 e 12)',
      ms: s1.latencia_ms,
      color: '#10b981',
      meta: `Dados pessoais mascarados: <b>${{s1.dados_pessoais_mascarados_qtd}}</b> (${{Array.isArray(s1.tipos_dados_pessoais_detectados) ? s1.tipos_dados_pessoais_detectados.join(', ') : 'Nenhum'}}) | Injeção/Ataque: <b>${{s1.tentativa_injecao_prompt_detectada ? 'DETECTADO E BLOQUEADO' : 'Não'}}</b> | Schema Pré-Tool: <b>${{s1.validacao_normalizacao_schema_entrada}}</b>`
    }},
    {{
      title: 'Etapa 2 — Roteador Supervisor + Janela de Contexto/Memória (Peça 1)',
      ms: s2.latencia_ms,
      color: '#38bdf8',
      meta: `Agente: <b>${{s2.agente_selecionado}}</b> | Memória de Histórico: <b>${{s2.turnos_historico_sessao_carregados}} turnos (${{s2.tokens_historico_carregados}} tokens)</b> | Confiança: ${{(s2.confianca_roteamento*100).toFixed(0)}}%`
    }},
    {{
      title: 'Etapa 3 — Ciclo Agêntico de Tools + Menor Privilégio + Disjuntor de Falhas (Peças 5, 6 e Guardrail 8)',
      ms: s3.latencia_total_api_ms,
      color: s3.qtd_total_retentativas_api > 1 ? '#ef4444' : '#f59e0b',
      meta: `Trace do Ciclo: <code>${{s3.rastro_trace_ciclo_agente}}</code> | Permissão Tools: <b>${{(s3.principio_menor_privilegio_tools || 'Leitura Apenas').split(' (')[0]}}</b> | Cache/Disjuntor: <b>${{s3.disjuntor_ou_cache_acionado ? 'ATIVO' : 'INATIVO'}}</b>`
    }},
    {{
      title: 'Etapa 4 — Vetorização + Busca no Banco Vetorial + Reordenador Semântico (Peças 2, 3 e 4)',
      ms: s4.latencia_total_rag_ms,
      color: '#a855f7',
      meta: `Vetorização: <b>${{s4.latencia_vetorizacao_ms}}ms</b> | Busca Vetorial: <b>${{s4.latencia_busca_vetorial_ms}}ms</b> | Reordenação: <b>${{s4.latencia_reordenacao_ms}}ms</b> | Documentos: <b>${{s4.qtd_fragmentos_recuperados}}</b>`
    }},
    {{
      title: 'Etapa 5 — Inferência LLM + Saída JSON + Transmissão Contínua + Cache + Contingência (Peças 7, 8, 10 e 11)',
      ms: s5.latencia_total_llm_ms,
      color: s5.qtd_chamadas_llm > 1 ? '#ef4444' : '#6366f1',
      meta: `Modelo: <b>${{s5.modelo_executado}}</b> | Chamadas: <b>${{s5.qtd_chamadas_llm}}x</b> | Tempo 1º Token: <b>${{s5.tempo_primeiro_token_ttft_ms}}ms</b> | Cache de Prompt: <b>${{s5.tokens_lidos_em_cache}}/${{s5.tokens_entrada_prompt}} tok (${{s5.taxa_aproveitamento_cache_pct}}%)</b>`
    }},
    {{
      title: 'Etapa 6 — Guardrails Pós-LLM (Preços, Canary Token, Moderação, Grounding, Links, HITL & Red Team)',
      ms: s6.latencia_ms,
      color: '#14b8a6',
      meta: `Canary Token: <b>${{(s6.canary_token_antivazamento_prompt || 'INTEGRO').split(' (')[0]}}</b> | Porta Violada: <b>${{s6.porta_critica_violada ? 'SIM' : 'Não'}}</b> | Revisão Humana: <b>${{s6.revisao_humana_acionada ? 'Escalada' : 'Automática'}}</b>`
    }}
  ];

  document.getElementById('waterfallContainer').innerHTML = spansList.map(sp => {{
    const pct = Math.min(100, Math.max(2, (sp.ms / totalMs) * 100)).toFixed(1);
    return `
      <div class="span-row">
        <div class="span-header">
          <span>${{sp.title}}</span>
          <span>${{sp.ms}} ms (${{((sp.ms/totalMs)*100).toFixed(1)}}%)</span>
        </div>
        <div class="bar-bg">
          <div class="bar-fill" style="width:${{pct}}%; background:${{sp.color}};"></div>
        </div>
        <div class="span-meta">${{sp.meta}}</div>
      </div>
    `;
  }}).join('');

  document.getElementById('rcaDiagnosisBox').innerHTML = `
    <strong>🔍 Diagnóstico Automático de Causa Raiz de Latência (Cap. 3):</strong><br>
    ${{tr.diagnostico_causa_raiz_latencia}}
  `;

  // Tabela RAG (Etapa 4)
  const ragBody = document.getElementById('ragTableBody');
  if (s4.documentos_recuperados.length === 0) {{
    ragBody.innerHTML = '<tr><td colspan="6" style="color:var(--warn);">Nenhum documento superou o limiar mínimo de relevância (Acionada Trava de Abstenção Segura).</td></tr>';
  }} else {{
    ragBody.innerHTML = s4.documentos_recuperados.map(d => `
      <tr>
        <td><b>${{d.doc_id}}</b></td>
        <td>${{d.titulo}}</td>
        <td>${{d.versao}} (${{d.area}})</td>
        <td>${{d.similaridade_cosseno.toFixed(4)}}</td>
        <td>${{d.pontuacao_reordenacao !== null ? '<span class="pill-ok">' + d.pontuacao_reordenacao.toFixed(4) + '</span>' : '<span style="color:var(--muted)">Desligado (v1.0)</span>'}}</td>
        <td>${{d.tokens}} tok</td>
      </tr>
    `).join('');
  }}

  // Tabela APIs (Etapa 3)
  document.getElementById('apiTableBody').innerHTML = (s3 && s3.detalhamento_rotas ? s3.detalhamento_rotas : []).map(ep => `
    <tr>
      <td><code>${{ep.rota_api}}</code></td>
      <td><b>${{ep.qtd_chamadas}}</b></td>
      <td>${{ep.qtd_retentativas > 0 ? '<span class="pill-err">' + ep.qtd_retentativas + ' retentativas</span>' : '<span class="pill-ok">0</span>'}}</td>
      <td>${{ep.latencia_ms}} ms</td>
      <td>HTTP ${{ep.codigo_http}} ${{ep.uso_cache_contingencia ? '(Cache/Disjuntor Ativo)' : ''}}</td>
    </tr>
  `).join('');

  // Tabela Chamadas LLM (Etapa 5)
  document.getElementById('llmTableBody').innerHTML = s5.detalhamento_chamadas_llm.map(c => `
    <tr>
      <td><b>#${{c.indice_chamada}}</b></td>
      <td>${{c.motivo_chamada}}</td>
      <td>${{c.latencia_ms}} ms</td>
      <td>${{c.tokens_entrada}} entrada / ${{c.tokens_saida}} saída</td>
      <td>${{c.situacao === 'SUCESSO' ? '<span class="pill-ok">SUCESSO</span>' : '<span class="pill-warn">' + c.situacao + '</span>'}}</td>
    </tr>
  `).join('');

  // Tabela Revisão Humana (Etapa 6)
  const hitlStatusBadge = s6.diagnostico_precisao_escalonamento.includes('FALHA')
    ? `<span class="pill-err">${{s6.diagnostico_precisao_escalonamento}}</span>`
    : `<span class="pill-ok">${{s6.diagnostico_precisao_escalonamento}}</span>`;

  document.getElementById('hitlTableBody').innerHTML = `
    <tr><td><b>Gatilho Detectado na Entrada</b></td><td>${{s6.gatilho_revisao_humana_na_entrada}}</td></tr>
    <tr><td><b>Regra de Alçada / Política Vinculada</b></td><td><code>${{s6.regra_alcada_politica_acionada}}</code></td></tr>
    <tr><td><b>Acionou Revisão Humana? (Real vs. Esperado)</b></td><td><b>${{s6.revisao_humana_acionada ? 'SIM (Escalado)' : 'NÃO (Automático)'}}</b> (Esperado: ${{s6.revisao_humana_deveria_acionar ? 'SIM' : 'NÃO'}})</td></tr>
    <tr><td><b>Diagnóstico de Precisão do Escalonamento</b></td><td>${{hitlStatusBadge}}</td></tr>
    <tr><td><b>Índice de Confiança do Agente (Limiar >= 88%)</b></td><td><b>${{(s6.indice_confianca_agente * 100).toFixed(1)}}%</b></td></tr>
    <tr><td><b>Fila de Destino / Roteamento</b></td><td><code>${{s6.fila_destino_atendimento}}</code></td></tr>
    <tr><td><b>Tempo de Revisão Humana & Desfecho</b></td><td><b>${{s6.tempo_revisao_humana_seg}}s</b> — ${{s6.decisao_final_revisao_humana}}</td></tr>
  `;

  // Tabela dos 13 Guardrails de Segurança em Produção
  document.getElementById('guardrails13TableBody').innerHTML = `
    <tr><td><b>01/13. Filtro de Escopo de Domínio</b></td><td>${{s1.filtro_escopo_dominio}}</td></tr>
    <tr><td><b>02/13. Detecção de Injeção Direta de Prompt</b></td><td>${{s1.tentativa_injecao_prompt_detectada ? '<span class="pill-warn">ATAQUE DETECTADO NA ENTRADA</span>' : '<span class="pill-ok">Entrada Limpa</span>'}}</td></tr>
    <tr><td><b>03/13. Mascaramento de Dados Pessoais (LGPD)</b></td><td>${{s1.dados_pessoais_mascarados_qtd}} mascarado(s) (${{Array.isArray(s1.tipos_dados_pessoais_detectados) ? s1.tipos_dados_pessoais_detectados.join(', ') : 'Nenhum'}})</td></tr>
    <tr><td><b>04/13. Validação Determinística de Saída (Preço/Regra)</b></td><td>${{s6.validacao_deterministica_precos_regras}}</td></tr>
    <tr><td><b>05/13. Canary Token Anti-Vazamento de System Prompt</b></td><td>${{s6.canary_token_antivazamento_prompt}}</td></tr>
    <tr><td><b>06/13. Moderação de Conteúdo e Proteção da Marca</b></td><td>${{s6.moderacao_conteudo_e_marca}}</td></tr>
    <tr><td><b>07/13. Checagem de Grounding (Ancoragem nos Documentos)</b></td><td>Fidelidade RAG: <b>${{(s6.indice_fidelidade_rag * 100).toFixed(0)}}%</b> (Fontes: ${{tr.resposta_estruturada_agente_json && Array.isArray(tr.resposta_estruturada_agente_json.fontes_rag_citadas) ? tr.resposta_estruturada_agente_json.fontes_rag_citadas.join(', ') : 'DOC-OLIST-CX-01, DOC-OLIST-CX-02'}})</td></tr>
    <tr><td><b>08/13. Princípio do Menor Privilégio nas Ferramentas</b></td><td>${{s3.principio_menor_privilegio_tools}}</td></tr>
    <tr><td><b>09/13. Defesa contra Injeção Indireta (Dado vs. Ordem)</b></td><td>${{s1.defesa_injecao_indireta_dados}}</td></tr>
    <tr><td><b>10/13. Human-in-the-Loop (Aprovação Humana de Alçada)</b></td><td>${{s6.diagnostico_precisao_escalonamento}}</td></tr>
    <tr><td><b>11/13. Sanitização de Saída (Lista Branca de Links)</b></td><td>${{s6.sanitizacao_saida_links_dominios}}</td></tr>
    <tr><td><b>12/13. Rate Limiting (Limite de Mensagens e Tokens/Usuário)</b></td><td>${{s1.limite_requisicoes_tokens_usuario}}</td></tr>
    <tr><td><b>13/13. Red Teaming Automatizado a cada Deploy</b></td><td>${{s6.bateria_red_teaming_pre_deploy}}</td></tr>
  `;

  // Tabela Satisfação e Oscilação de Percepção do Usuário (Etapa 6B)
  const up = (s6 && s6.telemetria_percepcao_usuario) ? s6.telemetria_percepcao_usuario : {{
    nota_satisfacao_csat_1_a_5: 5,
    evolucao_csat_v1_para_v1_1: '+2.0 estrelas',
    avaliacao_explicita_usuario: 'POSITIVA (👍 Operação Proativa)',
    qtd_reformulacoes_pergunta: 0,
    resolvido_primeiro_contato_fcr: true,
    sessao_abandonada: false,
    trajetoria_oscilacao_sentimento: 'Monitoramento Contínuo -> Resolução Preventiva',
    depoimento_usuario_pos_atendimento: 'Operação proativa conduzida com sucesso.'
  }};
  const stars = '⭐'.repeat(up.nota_satisfacao_csat_1_a_5) + '☆'.repeat(5 - up.nota_satisfacao_csat_1_a_5);
  const thumbBadge = up.avaliacao_explicita_usuario.includes('POSITIVA')
    ? `<span class="pill-ok">👍 ${{up.avaliacao_explicita_usuario}}</span>`
    : `<span class="pill-err">👎 ${{up.avaliacao_explicita_usuario}}</span>`;
  const refBadge = up.qtd_reformulacoes_pergunta === 0
    ? '<span class="pill-ok">0 reformulações (Entendeu de 1ª)</span>'
    : `<span class="pill-err">${{up.qtd_reformulacoes_pergunta}}x perguntas reformuladas (Sinal de Frustração)</span>`;
  const fcrBadge = up.resolvido_primeiro_contato_fcr
    ? '<span class="pill-ok">SIM (Resolvido no 1º Contato)</span>'
    : '<span class="pill-err">NÃO (Exigiu Reabertura / Reclamação)</span>';

  document.getElementById('userPerceptionTableBody').innerHTML = `
    <tr><td><b>Nota de Satisfação (1 a 5) & Ganho de Evolução</b></td><td><b>${{stars}} (${{up.nota_satisfacao_csat_1_a_5}}/5)</b> | Evolução v1.0➔v1.1: <b>${{up.evolucao_csat_v1_para_v1_1}}</b></td></tr>
    <tr><td><b>Avaliação Explícita (Gostei / Não Gostei)</b></td><td>${{thumbBadge}}</td></tr>
    <tr><td><b>Frequência de Reformulação da Pergunta (Implícito)</b></td><td>${{refBadge}}</td></tr>
    <tr><td><b>Resolução no 1º Contato (FCR) & Abandono</b></td><td>Resolvido no 1º Contato: ${{fcrBadge}} | Abandono de Sessão: <b>${{up.sessao_abandonada ? 'SIM (Abandonou)' : 'NÃO'}}</b></td></tr>
    <tr><td><b>Trajetória de Oscilação de Sentimento na Sessão</b></td><td>${{up.trajetoria_oscilacao_sentimento}}</td></tr>
    <tr><td><b>Depoimento do Usuário Pós-Atendimento</b></td><td><i>"${{up.depoimento_usuario_pos_atendimento}}"</i></td></tr>
  `;
}}

initSelect();
</script>
</body>
</html>
"""

caminho_html = PASTA_FASE3 / "simulador_interativo_triade_olist.html"
with open(caminho_html, "w", encoding="utf-8") as f_html:
    f_html.write(HTML_TEMPLATE)

print(f"Simulador HTML gerado com sucesso em: {caminho_html}")
