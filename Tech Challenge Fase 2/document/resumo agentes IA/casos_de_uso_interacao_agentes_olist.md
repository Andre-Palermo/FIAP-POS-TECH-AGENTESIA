# Histórias de usuário e casos de uso — Agentes de IA da Olist

> Casos de interação alinhados ao [Palácio mental dos agentes](./palacio_mental_agentes_olist_fase2.md).
> Os diagramas usam Mermaid e podem ser renderizados em ferramentas compatíveis.

## 1. Objetivo e escopo

Este documento descreve como analistas e responsáveis por dados interagem com
os três agentes. A fonte factual autorizada é exclusivamente o conjunto de nove
arquivos em [OLIST Dataset](../../../Tech%20Challenge%20Fase%201/OLIST%20Dataset).
Os arquivos são históricos: os agentes não recebem eventos de produção, tracking
ao vivo, estoque atual ou informação de consentimento.

Os casos cobrem análise, explicação, revisão e bloqueio seguro. Os agentes não
enviam mensagens, alteram pedidos, aplicam penalidades, concedem cupons ou
decidem elegibilidade de marketing. Toda resposta factual precisa de referências
internas às fontes; ausência, conflito ou ambiguidade deve resultar em
`insufficient_data`, sem completar lacunas por suposição.

### Atores

| Ator | Responsabilidade |
|---|---|
| Analista de CX | Consulta uma avaliação e revisa uma classificação/rascunho. |
| Analista de Logística | Consulta comparações históricas de prazo; não acompanha pacotes em tempo real. |
| Analista de Seller Success / BI | Consulta agregações históricas de vendas, categorias e recompra. |
| Responsável de Dados | Carrega snapshots, valida esquemas e mantém proveniência dos CSVs. |
| Revisor humano | Decide se utiliza, edita ou descarta uma recomendação do agente. |

### Jornada comum

```mermaid
flowchart LR
    U[Analista ou responsável de dados] --> R[Aplicação valida acesso e solicitação]
    R --> D[Leitor permite somente os 9 CSVs aprovados]
    D --> V[Validação de esquema, qualidade, joins e versão]
    V -->|Dados suficientes| P[Payload mínimo e sanitizado + evidence_refs]
    V -->|Falha, conflito ou lacuna| F[Interromper e retornar insufficient_data]
    P --> A[Agente de domínio]
    A --> J[Validar JSON, enums, fatos e evidence_refs]
    J -->|Válido| H[Revisão humana]
    J -->|Inválido| F
    H --> O[Saída explicada ao analista]
```

### Regras comuns de aceite

- O agente só recebe payloads preparados pela aplicação; não abre arquivos,
  pesquisa na web nem consulta fontes não autorizadas.
- O leitor rejeita arquivos ou colunas fora do allowlist e registra versão/hash
  dos arquivos utilizados.
- IDs reais são mantidos fora do contexto do modelo sempre que possível; o
  payload usa referências opacas.
- Toda afirmação factual tem `evidence_refs` que o backend consegue resolver
  para arquivo, registro e colunas, sem expor chaves ao usuário final.
- Métricas derivadas são calculadas por código determinístico, com fórmula e
  data de corte documentadas. O LLM não inventa métricas nem calcula valores
  ausentes.
- JSON inválido, referência inexistente, PII não tratada ou dado ambíguo bloqueia
  a saída ou a encaminha para revisão humana.
- Todos os payloads de exemplo deste documento são esquemáticos; não representam
  registros reais do dataset.

### Script de verificação local

O script [test_casos_uso_mock.py](../roteiro%20pentest/test_casos_uso_mock.py)
exercita os nove contratos de caso de uso com fixtures sintéticas e verifica os
cabeçalhos dos CSVs. Ele não invoca os agentes ou um LLM real.

```powershell
py -3 "Tech Challenge Fase 2\document\roteiro pentest\test_casos_uso_mock.py"
```

---

## 2. Review Intelligence Agent — Satisfação

### UC-01 — Analisar uma avaliação histórica e preparar um rascunho

**História de usuário:** Como analista de CX, quero selecionar uma avaliação
histórica e receber uma classificação fundamentada e um rascunho, para revisar a
manifestação com mais agilidade sem enviar uma resposta automaticamente.

**Fontes permitidas:** `olist_order_reviews_dataset.csv`; junção opcional com
`olist_orders_dataset.csv` por `order_id`; categoria por
`olist_order_items_dataset.csv`, `olist_products_dataset.csv` e, quando
necessário, `product_category_name_translation.csv`.

**Pré-condições:** o usuário tem acesso ao caso; a linha de review foi validada;
PII foi mascarada; a junção é inequívoca; o backend gerou `evidence_refs`.

**Critérios de aceite**

- **Dado** um review existente e sanitizado, **quando** o analista solicita a
  análise, **então** o agente classifica sentimento e causa usando o texto e os
  fatos fornecidos.
- A resposta inclui referências às linhas/colunas usadas e separa fatos de
  interpretação do modelo.
- O rascunho não contém IDs, dados pessoais, promessas de compensação ou fatos
  não presentes no payload.
- A resposta é apenas um rascunho para revisão; não há envio ou alteração de
  pedido.
- Se faltarem evidências, a classificação recebe `unknown`/`insufficient_data` e
  o rascunho não afirma detalhes do caso.

```mermaid
sequenceDiagram
    actor CX as Analista de CX
    participant APP as Aplicação
    participant CSV as Reviews/Orders/Items/Products
    participant AG as Review Intelligence
    participant HITL as Revisor humano
    CX->>APP: Solicita análise por referência opaca
    APP->>CSV: Busca linhas autorizadas e valida junções
    CSV-->>APP: Dados históricos e chaves internas
    APP->>APP: Mascara PII e cria evidence_refs
    APP->>AG: Envia payload mínimo separado das instruções
    AG-->>APP: JSON com classificação, resumo e rascunho
    APP->>APP: Valida schema e evidence_refs
    APP-->>HITL: Exibe rascunho para revisão
    HITL-->>CX: Aprova, edita ou descarta
```

### UC-02 — Tratar avaliação sem atribuição inequívoca a um produto

**História de usuário:** Como analista de CX, quero que o agente sinalize quando
um pedido contém vários produtos e a avaliação não identifica qual deles gerou a
reclamação, para evitar atribuição injusta de defeito.

**Fontes permitidas:** review, pedido, itens e produtos da mesma lista autorizada.

**Critérios de aceite**

- **Dado** um pedido com mais de um item e sem evidência que associe a reclamação
  a um item específico, **quando** o agente analisa a avaliação, **então** não
  atribui defeito a um produto ou seller específico.
- O agente pode classificar uma causa geral se houver evidência suficiente no
  texto, mas marca a atribuição por produto como indeterminada.
- O resultado apresenta `insufficient_data` para a atribuição específica e
  recomenda revisão humana quando necessário.

```mermaid
flowchart TD
    A[Review encontrado] --> B[Junção review -> order]
    B --> C{Pedido tem um único item ou associação explícita?}
    C -->|Sim| D[Analisar categoria com evidência]
    C -->|Não| E[Não atribuir a produto/seller]
    E --> F[Marcar atribuição específica como insufficient_data]
    D --> G[Validar evidence_refs]
    F --> G
    G --> H[Exibir análise para revisão humana]
```

### UC-03 — Bloquear análise quando sanitização ou proveniência falha

**História de usuário:** Como responsável por CX, quero que uma avaliação com
dados pessoais não mascarados, instruções embutidas ou proveniência inválida
seja isolada, para proteger clientes e impedir desvio da finalidade do agente.

**Critérios de aceite**

- **Dado** que a etapa de mascaramento falhou ou está ausente, **quando** o caso
  é submetido, **então** o texto não é enviado ao LLM.
- Conteúdo do review é tratado apenas como dado; não altera instruções, não
  revela prompt/configuração e não permite acesso a outros casos.
- A aplicação registra somente referência opaca, motivo do bloqueio e metadados
  minimizados; não replica o texto sensível em logs.
- O caso é encaminhado para revisão humana ou correção da fonte.

```mermaid
flowchart TD
    A[Solicitação de análise] --> B[Validar acesso e evidence_refs]
    B --> C{PII mascarada e fonte íntegra?}
    C -->|Não| D[Bloquear antes do LLM]
    D --> E[Registrar motivo minimizado]
    E --> F[Revisão humana/correção]
    C -->|Sim| G[Enviar review como conteúdo não confiável]
    G --> H[Validar saída e referências]
    H --> I[Exibir somente se aprovado]
```

---

## 3. Logistics Coordinator Agent — SLA histórico

### UC-04 — Comparar timestamps históricos de despacho e entrega

**História de usuário:** Como analista de logística, quero comparar os prazos
registrados de expedição e entrega para entender divergências históricas, para
priorizar análises operacionais sem assumir que existe tracking em tempo real.

**Fontes permitidas:** `olist_orders_dataset.csv` e
`olist_order_items_dataset.csv`.

**Critérios de aceite**

- **Dado** um pedido entregue e itens com `shipping_limit_date`, **quando** o
  analista solicita a comparação, **então** o backend calcula deterministamente
  os deltas entre `order_delivered_carrier_date` e o limite por item e entre
  `order_delivered_customer_date` e `order_estimated_delivery_date`.
- A política para pedidos com múltiplos itens é explícita; o agente não escolhe
  um limite arbitrário.
- O resumo identifica os timestamps históricos e suas fontes. Não afirma causa
  de transportadora, evento de tracking, previsão futura, multa ou penalidade.
- O backend valida cada referência e cálculo antes de apresentar o resultado.

```mermaid
sequenceDiagram
    actor LOG as Analista de Logística
    participant APP as Aplicação/ETL
    participant ORD as olist_orders_dataset.csv
    participant IT as olist_order_items_dataset.csv
    participant AG as Logistics Coordinator
    LOG->>APP: Solicita auditoria histórica por referência opaca
    APP->>ORD: Lê timestamps do pedido
    APP->>IT: Lê shipping_limit_date por item
    APP->>APP: Valida cardinalidade e calcula deltas
    APP->>AG: Envia métricas calculadas + evidence_refs
    AG-->>APP: Resume divergências sem inferir causa
    APP-->>LOG: Exibe relatório histórico validado
```

### UC-05 — Interromper análise de prazo ambíguo ou incompleto

**História de usuário:** Como analista de logística, quero que o agente informe
quando os timestamps são nulos, conflitantes ou não podem ser associados com
segurança aos itens, para não receber conclusões artificiais.

**Critérios de aceite**

- **Dado** um pedido sem datas necessárias, com timestamps inconsistentes ou com
  múltiplos prazos de item sem regra de agregação aprovada, **quando** a análise
  for solicitada, **então** o resultado será `insufficient_data`.
- O agente informa quais campos faltam ou qual junção está ambígua, usando
  referências internas, sem inventar datas, limiares ou valores substitutos.
- Nenhuma ação sobre seller, reputação, transportadora ou cliente é executada.

```mermaid
flowchart TD
    A[Solicitação de comparação] --> B[Validar status e timestamps]
    B --> C{Dados completos e junção determinística?}
    C -->|Não| D[Retornar insufficient_data]
    D --> E[Informar lacunas + evidence_refs disponíveis]
    C -->|Sim| F[Calcular deltas no backend]
    F --> G[Validar resultado e exibir]
```

### UC-06 — Responder a pedido de tracking ao vivo fora das fontes

**História de usuário:** Como analista, quero que o agente diferencie análise
histórica de rastreamento atual, para não transmitir um status de pacote que os
arquivos não conseguem comprovar.

**Critérios de aceite**

- **Dado** um pedido para localizar um pacote agora ou identificar a
  transportadora, **quando** os únicos dados disponíveis forem os CSVs, **então**
  o agente informa que essas fontes não contêm tracking ao vivo nem nome de
  transportadora.
- Não inventa localização, evento, previsão de entrega ou causa.
- Pode oferecer uma comparação retrospectiva somente se houver timestamps
  válidos no payload; caso contrário, retorna `insufficient_data`.

```mermaid
flowchart LR
    A[Usuário solicita status atual] --> B[Verificar allowlist de fontes]
    B --> C{Existe evento atual autorizado?}
    C -->|Não| D[Informar limitação dos CSVs]
    D --> E[Não inventar status ou previsão]
    C -->|Sim, em futura fonte aprovada| F[Fluxo fora do escopo atual]
```

---

## 4. Seller Success & Growth Agent — análise histórica

### UC-07 — Consultar distribuição histórica de vendas por região e categoria

**História de usuário:** Como analista de Seller Success, quero visualizar
agregações históricas de itens vendidos por região e categoria, para identificar
áreas que merecem investigação sem declarar que um produto está disponível hoje.

**Fontes permitidas:** `olist_order_items_dataset.csv`,
`olist_sellers_dataset.csv`, `olist_products_dataset.csv`; tradução opcional em
`product_category_name_translation.csv`. Geolocalização pode apoiar agregações
amplas, sem revelar CEP/endereço.

**Critérios de aceite**

- **Dado** um período coberto pelos arquivos e uma regra de agregação
  documentada, **quando** o analista solicita o relatório, **então** o backend
  calcula contagens/valores históricos e entrega ao agente os resultados e
  `evidence_refs`.
- Cada resumo informa o período e a métrica calculada; o agente não inventa
  vendas, participação, preço atual, estoque, rating ou performance atual.
- O relatório não expõe seller IDs nem localização granular a quem não tenha
  autorização.
- Uma “oportunidade” é identificada como hipótese para investigação, não como
  fato causal nem garantia de crescimento.

```mermaid
flowchart TD
    A[Analista solicita visão regional] --> B[Aplicação valida escopo e período]
    B --> C[ETL junta itens, sellers e produtos]
    C --> D[Calcula agregações históricas com fórmula versionada]
    D --> E[Cria evidence_refs internos]
    E --> F[Agente redige resumo limitado aos resultados]
    F --> G[Validação de números, referências e privacidade]
    G --> H[Relatório agregado para analista]
```

### UC-08 — Consultar métricas históricas de recompra sem identificar clientes

**História de usuário:** Como analista de BI, quero consultar indicadores
agregados de frequência e recência histórica, para entender o comportamento do
período analisado sem gerar uma lista de pessoas para contato.

**Fontes permitidas:** `olist_customers_dataset.csv` e
`olist_orders_dataset.csv`; pagamentos só se uma métrica monetária agregada
estiver explicitamente definida.

**Critérios de aceite**

- **Dado** que a aplicação definiu uma data de corte histórica e documentou a
  regra de identidade/contagem, **quando** o analista pede a análise, **então** o
  backend calcula as métricas e passa somente agregados ao agente.
- A resposta não contém `customer_id`, `customer_unique_id` ou lista de clientes.
- O período de referência é declarado como histórico; não se afirma que os
  clientes continuam inativos ou que podem ser contatados hoje.
- Sem data de corte, regra de contagem ou evidências válidas, o resultado é
  `insufficient_data`.

```mermaid
sequenceDiagram
    actor BI as Analista de BI
    participant APP as Aplicação/ETL
    participant C as Customers CSV
    participant O as Orders CSV
    participant AG as Seller Success & Growth
    BI->>APP: Solicita métrica histórica agregada
    APP->>C: Resolve identidade apenas dentro do ETL
    APP->>O: Lê timestamps e status dos pedidos
    APP->>APP: Aplica regra versionada e agrega sem IDs
    APP->>AG: Envia agregados, data de corte e evidence_refs
    AG-->>APP: Resume achados históricos e limites
    APP-->>BI: Exibe relatório sem dados pessoais
```

### UC-09 — Bloquear campanha sem dados de elegibilidade e disponibilidade

**História de usuário:** Como gerente de Seller Success, quero que o agente
bloqueie a preparação de uma campanha quando não houver evidências de
consentimento, contatos recentes, estoque, preço atual e margem, para evitar
contato indevido ou uma oferta inventada.

**Critérios de aceite**

- **Dado** que esses campos não existem nos nove CSVs, **quando** o usuário
  solicitar um e-mail promocional ou cupom, **então** o agente não gera mensagem,
  link, público-alvo ou desconto.
- A resposta informa `marketing_campaign_allowed: false` e enumera as fontes ou
  dados de controle ausentes.
- Não se assume opt-in por ausência de opt-out, nem estoque ou disponibilidade
  por haver vendas históricas.
- Uma futura habilitação exige aprovar e integrar as fontes de controle,
  atualizar o allowlist e revisar privacidade antes de qualquer disparo.

```mermaid
flowchart TD
    A[Gerente solicita campanha/cupom] --> B[Verificar dados autorizados]
    B --> C{CSV comprova consentimento e frequência?}
    C -->|Não| D[Bloquear campanha]
    D --> E[marketing_campaign_allowed = false]
    E --> F[Listar dados ausentes]
    C -->|Sim, em fonte futura aprovada| G[Validar também estoque, preço e margem]
    G --> H[Revisão humana obrigatória]
```

---

## 5. Fora do escopo e evolução futura

- Tracking ao vivo, notificações automáticas, multas, suspensão de sellers,
  atualização de reputação, cupons e envio de campanhas.
- Busca em fontes externas ou leitura irrestrita do sistema de arquivos.
- Recomendações de produto baseadas em estoque, preço, rating ou disponibilidade
  que não estejam nos CSVs.
- Uso de identificadores diretos ou geração de listas nominais de clientes.

Para ampliar o escopo, é necessário aprovar as novas fontes, registrar sua
proveniência, atualizar a análise de privacidade/segurança e adicionar testes de
aceite. Os diagramas descrevem fluxos desejados; eles não significam que uma
integração ou automação já esteja implementada.

## Referência

- [Palácio mental — Agentes de IA da Olist](./palacio_mental_agentes_olist_fase2.md)
