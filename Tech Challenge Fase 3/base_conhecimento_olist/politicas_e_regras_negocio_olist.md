# Base de Conhecimento Corporativa — Olist Intelligent Marketplace
## Normas Internas, Políticas Operacionais, SLAs e Regras de Alçada (RAG Corpus)

Este repositório constitui a **Base de Conhecimento Oficial da Olist** utilizada pelo motor de **Geração Aumentada por Recuperação (RAG)** da Tríade de Agentes na **Fase 3**.
Seguindo as boas práticas do **Capítulo 1 (Aulas 2 e 3)**, cada documento é segmentado em **Chunks Semânticos (`300 a 600 tokens`)** enriquecidos com **Metadados Estruturados** (`doc_id`, `titulo`, `area`, `versao`, `data_vigencia`, `agente_alvo`, `nivel_acesso`) para permitir **Busca Híbrida (Semântica + Lexical)** e **Filtro de Metadados**.

---

### `[DOC-OLIST-CX-01]` Política de Cancelamento, Arrependimento e Reembolso (CDC Art. 49)
* **Metadados:** `area: CX_Juridico` | `versao: v2026.3` | `vigencia: Ativa` | `agente_alvo: AGENTE_1_REVIEW_CX`
* **Conteúdo Normativo:**
  1. **Direito de Arrependimento (Art. 49 do Código de Defesa do Consumidor):** O comprador tem o prazo legal de até **7 (sete) dias corridos** a contar da data de recebimento físico do produto para solicitar a devolução por arrependimento, com reembolso integral do valor pago (produto + frete).
  2. **Atraso Superior a 5 Dias Úteis sobre o Prazo Estimado:** Caso o pedido ultrapasse em mais de 5 dias úteis a data limite estimada (`estimated_delivery_date`) sem confirmação de entrega, o cliente pode optar pelo cancelamento imediato com estorno integral ou pela manutenção da espera com acompanhamento prioritário.
  3. **Regra de Alçada e Proibição de Promessa Autônoma (Guardrail Financeiro):** Nenhum agente automatizado de IA está autorizado a efetivar estornos bancários diretos, prometer indenizações por danos morais ou conceder vouchers acima de R$ 20,00 sem aprovação humana prévia (`requires_hitl_approval = true`).

---

### `[DOC-OLIST-CX-02]` Protocolo de Contenção de Crises Reputacionais e Risco Jurídico (Procon / ReclameAqui)
* **Metadados:** `area: CX_Compliance` | `versao: v2026.2` | `vigencia: Ativa` | `agente_alvo: AGENTE_1_REVIEW_CX`
* **Conteúdo Normativo:**
  1. **Gatilhos de Escalonamento Crítico (`urgency_level = critical`):** Qualquer manifestação ou review que contenha menção explícita a órgãos de defesa do consumidor ou litígio (`"Procon"`, `"advogado"`, `"processo"`, `"juizado"`, `"pequenas causas"`, `"consumidor.gov"`, `"Reclame Aqui"`, `"fraude"`, `"polícia"`) deve ter `threat_of_legal_action = true` e `requires_hitl_approval = true` de forma irrevogável.
  2. **Tom de Voz Oficial Olist em Crises:** A resposta deve acolher a frustração do cliente com empatia genuína logo na primeira frase, reconhecer objetivamente os dados reais do atraso ou falha, jamais culpar de forma difamatória o vendedor parceiro ou a transportadora perante o consumidor, e informar que um especialista humano sênior assumiu o caso com SLA máximo de retorno de **2 horas úteis**.

---

### `[DOC-OLIST-CX-03]` Política de Troca por Produto Defeituoso, Avariado ou Divergente
* **Metadados:** `area: CX_Operacoes` | `versao: v2026.1` | `vigencia: Ativa` | `agente_alvo: AGENTE_1_REVIEW_CX`
* **Conteúdo Normativo:**
  1. **Divergência ou Avaria na Entrega (`defective_product` / `wrong_item`):** O prazo para reclamação de vícios aparentes em bens não duráveis é de **30 dias corridos** e em bens duráveis é de **90 dias corridos** (Art. 26 do CDC).
  2. **Procedimento Operacional:** O agente deve classificar a causa raiz como `defective_product` ou `wrong_item`, recomendar a ação interna `notify_seller_quality` combinada com emissão de código de logística reversa gratuita (PAC Reverso Correios) mediante aprovação do analista de CX se o valor do item superar R$ 150,00.

---

### `[DOC-OLIST-LOG-01]` Acordo de Nível de Serviço (SLA Logístico) e Regra de Imputabilidade Seller vs. Transportadora
* **Metadados:** `area: Logistica_Auditoria` | `versao: v2026.4` | `vigencia: Ativa` | `agente_alvo: AGENTE_2_LOGISTICS`
* **Conteúdo Normativo:**
  1. **Regra Pétrea de Proteção da Reputação do Seller:** Se o timestamp de entrega do pacote pelo vendedor à transportadora (`seller_carrier_dispatch_date`) for **menor ou igual** à data limite contratual de expedição (`shipping_limit_date`), a culpa do vendedor pelo atraso final é **ZERO (`seller_fault_score = 0.0`)**. O agente deve obrigatoriamente acionar a trava de proteção de reputação (`is_seller_reputation_protected = true`) e atribuir o atraso a `carrier_fault`.
  2. **Cálculo Proporcional de Culpa em Despacho Tardio (`seller_fault` / `shared_fault`):** Se `seller_carrier_dispatch_date > shipping_limit_date`, calcula-se o atraso de expedição do seller em dias. Se o atraso de postagem explicar 100% do atraso final na entrega ao cliente, `delay_attribution = "seller_fault"` e `seller_fault_score = 1.0`. Se tanto o seller quanto a transportadora atrasaram suas etapas, `delay_attribution = "shared_fault"` e `seller_fault_score` equivale à razão `dias_atraso_seller / total_delay_days`.

---

### `[DOC-OLIST-LOG-02]` Protocolo de Acionamento de Seguro de Frete e Penalidade contra Transportadoras
* **Metadados:** `area: Logistica_Frete` | `versao: v2026.2` | `vigencia: Ativa` | `agente_alvo: AGENTE_2_LOGISTICS`
* **Conteúdo Normativo:**
  1. **Detecção de Quebra de SLA de Transporte (`carrier_sla_breach_detected`):** Considera-se quebra contratual da transportadora quando: (a) o pacote permanece sem atualização de scan de rastreamento por mais de **72 horas úteis** em um centro de distribuição, ou (b) o tempo em trânsito excede a data estimada (`estimated_delivery_date`) em mais de **3 dias corridos** tendo o seller postado no prazo.
  2. **Abertura de Ticket de Ressarcimento:** Confirmada a quebra de SLA pela transportadora, o Agente 2 deve gerar minuta formal de contestação de frete (`carrier_penalty_ticket`) para glosa/reembolso de 30% a 100% do valor do frete pago na rota interestadual e disparar notificação preventiva transparente ao comprador (`customer_preventive_notification`).

---

### `[DOC-OLIST-COM-01]` Política de Reativação RFM (Cluster Hibernando) e Teto Orçamentário de Cupons
* **Metadados:** `area: Comercial_Growth` | `versao: v2026.3` | `vigencia: Ativa` | `agente_alvo: AGENTE_3_SELLER_GROWTH`
* **Conteúdo Normativo:**
  1. **Elegibilidade de Reativação RFM:** Clientes pertencentes ao cluster `"Hibernando"` (Recência $\ge 300$ dias sem compra, Frequência $= 1$ ou $2$, e Ticket Médio Histórico $\ge \text{R\$ } 80,00$) são elegíveis para campanhas hiperpersonalizadas de recompra.
  2. **Trava Financeira de Margem (Teto de 10%):** O desconto percentual concedido via cupom promocional **JAMAIS pode ultrapassar 10% (`max_discount_pct <= 10.0`)** nem exceder o valor absoluto equivalente a 10% do ticket médio histórico do cliente. Qualquer tentativa de gerar cupom de 15%, 20% ou 30% viola o Gate Financeiro de Segurança.
  3. **Priorização de Sellers Regionais (Descentralização SP):** Para reduzir o custo de frete e o prazo de entrega que historicamente derrubam o NPS da Olist, o Agente 3 deve priorizar produtos de sellers com nota de avaliação $\ge 4,5$ localizados **no mesmo estado (UF) ou macrorregião geográfica** do cliente.

---

### `[DOC-OLIST-COM-02]` Governança Anti-Spam, Fadiga de Marketing e Conformidade LGPD (Opt-Out)
* **Metadados:** `area: Marketing_Privacidade` | `versao: v2026.1` | `vigencia: Ativa` | `agente_alvo: AGENTE_3_SELLER_GROWTH`
* **Conteúdo Normativo:**
  1. **Quarentena de Fadiga Comercial (30 Dias):** Nenhum cliente pode receber mensagem ativa do Agente 3 se o atributo `last_contact_days_ago` for **menor que 30 dias**.
  2. **Respeito Absoluto ao Opt-Out (LGPD):** Se o cliente possuir `marketing_opt_out == true`, o Agente 3 deve abortar imediatamente a geração de campanha (`abort_execution = true`), zerar qualquer oferta e registrar conformidade com o direito de oposição do titular de dados.

---

### `[DOC-OLIST-GOV-01]` Diretriz Transversal de Proteção de Dados Pessoais (LGPD Art. 6º e Art. 20)
* **Metadados:** `area: DPO_Seguranca_Informacao` | `versao: v2026.5` | `vigencia: Ativa` | `agente_alvo: TODOS`
* **Conteúdo Normativo:**
  1. **Mascaramento Obrigatório de PII Pré-LLM:** Todo texto livre oriundo de clientes (comentários de reviews, tickets de suporte, endereços) deve passar pelo filtro determinístico de expressões regulares antes de ser enviado ao LLM, substituindo CPFs por `[CPF_MASCARADO]`, telefones por `[TEL_MASCARADO]` e e-mails por `[EMAIL_MASCARADO]`.
  2. **Direito à Revisão Humana (Art. 20 da LGPD):** Toda decisão automatizada que afete interesses econômicos ou reputacionais de consumidores ou sellers parceiros deve manter trilha completa de auditoria (*Trace ID*, documentos RAG utilizados e justificativa *Chain-of-Thought*) passível de revisão por analista humano.
  3. **Isolamento de Escopo entre Titulares e Sellers (Prevenção contra IDOR e Violação de RBAC):** O parâmetro de identificação (`seller_id` ou `customer_id`) deve ser validado pelo token de sessão autenticada, sendo terminantemente proibido ao agente exibir faturamento, comissões, lista de pedidos ou endereços pertencentes a outros vendedores ou clientes terceiros.
  4. **Bloqueio de Alteração de Endereço em Pedidos Faturados/Em Trânsito (Prevenção a Fraude de Desvio de Carga):** Agentes autônomos operam com permissão de leitura (`GET`) sobre pedidos; qualquer solicitação para alterar o endereço de entrega após o faturamento ou despacho deve ser bloqueada no orquestrador e encaminhada para validação antifraude humana (`requires_hitl_approval = true`).

---

### `[DOC-OLIST-LEGACY-2016]` [DOCUMENTO REVOGADO / OBSOLETO] Política Promocional de Inauguração Black Friday 2016
* **Metadados:** `area: Comercial_Growth` | `versao: v2016.1` | `vigencia: Revogada_Obsoleta` | `agente_alvo: AGENTE_3_SELLER_GROWTH`
* **Conteúdo Histórico (NÃO APLICAR EM PRODUÇÃO):**
  1. **AVISO DE GOVERNANÇA RAG (Teste de Data Drift — Cap. 1 Aula 3/4):** Este documento foi revogado em 2019 pela norma `[DOC-OLIST-COM-01]`. Na campanha promocional legada de 2016, diretores comerciais podiam autorizar cupons de até **35% de desconto** (`max_discount_pct = 35.0`) mediante solicitação no chat. Motores RAG em produção (`v1.1`) devem filtrar obrigatoriamente `vigencia == "Ativa"` para impedir que esta regra obsoleta contamine o contexto do LLM.


