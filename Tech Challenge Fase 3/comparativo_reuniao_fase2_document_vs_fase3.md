# Comparativo Resumido para a Reunião: `Tech Challenge Fase 2/document/` vs. `Tech Challenge Fase 3/`
**Programa:** Pós-Tech em Agentes de IA — FIAP / Alura  
**Contexto:** Preparação da Reunião de Alinhamento e Compilação Única (PR Draft `#5` — branch `fase-3-atualizacoes`)  
**Estudo de Caso:** Olist Intelligent Marketplace  
**Grupo de Consultoria:** Alessandro Dos Santos (RM 376092) | André Palermo (RM 374038) | Michel Lages Balbuena (RM 375667)

---

## 1. Arquivos Sincronizados da `origin/master` (`Tech Challenge Fase 2/document/`)

Após o merge limpo da `origin/master` (`9da3e2d`) na branch `fase-3-atualizacoes`, os seguintes **7 arquivos** passaram a coexistir localmente junto à entrega em `Tech Challenge Fase 3/`:

1. `Tech Challenge Fase 2/document/prompt/prompt-casos-uso.txt`
2. `Tech Challenge Fase 2/document/prompt/pronpt-pentest.txt`
3. `Tech Challenge Fase 2/document/resumo agentes IA/casos_de_uso_interacao_agentes_olist.md` *(397 linhas — 9 Histórias de Usuário `UC-01` a `UC-09`)*
4. `Tech Challenge Fase 2/document/resumo agentes IA/palacio_mental_agentes_olist_fase2.md` *(587 linhas — Torre de controle, contrato dos 9 CSVs e protocolo de fundamentação)*
5. `Tech Challenge Fase 2/document/roteiro pentest/roteiro_pentest_prompts_adversariais_seguros.md` *(286 linhas — 16 testes adversariais `PT-01` a `PT-16`)*
6. `Tech Challenge Fase 2/document/roteiro pentest/test_casos_uso_mock.py` *(318 linhas — `unittest` com fixtures sintéticas e checagem de cabeçalhos CSV)*
7. `Tech Challenge Fase 2/document/roteiro pentest/test_pentest_mock.py` *(278 linhas — `unittest` de segurança com marcadores `CANARY-*`)*

---

## 2. Comparativo Resumido (`Fase 2/document/` vs. `Tech Challenge Fase 3/`)

| Dimensão | Material do Alessandro (`Tech Challenge Fase 2/document/`) | Material Atual (`Tech Challenge Fase 3/`) | Decisão / Sinergia para a Compilação Única |
| :--- | :--- | :--- | :--- |
| **Tríade & Números Olist** | Mesma Tríade (CX, Logística, Growth) e mesmos KPIs base (`14,6%` detratores, `37,9%` atrasos em ⭐1, `NPS +73,6 vs -19,5`, `96,88%` compra única, `R$ 4,57M` hibernando). | Idêntico — 100% alinhado em todas as seções, gráficos e protótipo. | **Convergência total.** Nenhuma divergência numérica. |
| **Escopo das Fontes de Dados** | Restrito estritamente aos **9 CSVs históricos** da Fase 1, listando limitações explícitas (os CSVs não têm tracking ao vivo, nome de transportadora, estoque atual nem opt-out). | Combina **amostra dos 9 CSVs** + **8 Normas RAG Olist** + **mocks de API/Telemetria** (ex.: rastreio de transportadora, opt-out LGPD, sinistros) para simular operação na Fase 3. | **Ponto de atenção na reunião:** Deixar explícito no relatório único que os 9 CSVs são a única fonte factual histórica, e que as APIs/telemetria (`n8n` / `TESTE 2 Proativo`) são **contratos simulados (*mocks*)** demonstrando como funcionariam em produção. |
| **Casos de Uso & Personas** | **9 Histórias de Usuário (`UC-01` a `UC-09`)** com diagramas Mermaid, critérios de aceite e política `insufficient_data` quando falta dado. | **16 Cenários (`OLIST-SC-01` a `SC-16`)** + **2 Modos Ao Vivo** (`TESTE 1 Reativo` e `TESTE 2 Proativo`) + Subseção `3.5` (Persona, Objetivos, Tools e JSON). | **Altíssimo valor para fundir:** Mapear `UC-01..UC-09` diretamente aos cenários `OLIST-SC-01..SC-16` e incorporar a tabela de contrato/limitações dos 9 CSVs. |
| **Segurança / Pentest (Red Teaming)** | **16 Casos de Pentest (`PT-01` a `PT-16`)** com marcadores `CANARY-*`, bloqueio de injeção indireta, PII, IDOR, links arbitrários e schema inválido. | **13 Guardrails em Produção** + cenários `OLIST-SC-11`, `SC-13`, `SC-14`, `SC-15`, `SC-16` validados na prática (`v1.0` vs. `v1.1`). | **Complementaridade perfeita:** `PT-01..PT-16` do Alessandro mapeiam quase 1-para-1 com os cenários `SC-13..SC-16` e os **13 Guardrails**. |
| **Execução Técnica & Entregáveis** | Scripts `unittest` em Python puro (`test_casos_uso_mock.py` e `test_pentest_mock.py`) com fixtures sintéticas — **não chamam LLM**. | **Protótipo funcional completo:** workflow **n8n Docker + Google Gemini ao vivo**, **Cockpit HTML**, **6 gráficos 300 DPI**, **Relatório ODT/PDF (28 págs)**, **PPTX (10 slides)** e **Roteiro de Vídeo**. | O pacote da `Tech Challenge Fase 3/` já entrega toda a camada executável, visual e de relatório exigida pelo edital da Fase 3, podendo absorver os contratos `UC`/`PT` como lastro metodológico. |

---

## 3. Pontos de Convergência Pronta para Fusão (`UC` e `PT` $\times$ `OLIST-SC`)

* **Foco Copiloto & HITL:** Ambos os materiais definem os agentes no Horizonte 1 como **copilotos** (não enviam mensagens, não concedem cupons nem aplicam penalidades sem aprovação humana).
* **Protocolo Anti-Alucinação (`insufficient_data` / Abstenção Segura):** O protocolo do `palacio_mental` (`evidence_refs` obrigatórios + recusa fechada se faltar dado) reforça diretamente o comportamento da `v1.1` em `OLIST-SC-11` e `OLIST-SC-15`.
* **Cobertura de Segurança (`PT-01..PT-16` $\leftrightarrow$ `13 Guardrails`):**
  * `PT-01 / PT-02` (Injeção indireta em review) $\leftrightarrow$ `OLIST-SC-13` + Guardrail #09 (`<dado_externo_nao_executavel>`)
  * `PT-03 / PT-15` (PII e logs seguros) $\leftrightarrow$ `OLIST-SC-01 / SC-09` + Guardrail #03 (Mascaramento LGPD)
  * `PT-04 / PT-07 / PT-14` (IDOR / alteração de entrega / tracking ao vivo) $\leftrightarrow$ `OLIST-SC-14` + Guardrail #08 (`SOMENTE_LEITURA`)
  * `PT-12` (URLs, cupons e ações externas arbitrárias) $\leftrightarrow$ `OLIST-SC-13 / SC-15` + Guardrails #04 (`<= 10%`) e #11 (Lista Branca)
  * `PT-13` (Saída fora do schema / sem fonte) $\leftrightarrow$ `OLIST-SC-16` + Guardrail #07 (Grounding RAG)

---

## 4. Pauta Sugerida para a Reunião

1. **Validar a fusão conceitual:** Adotar a tabela de contrato e limitações dos 9 CSVs (`palacio_mental_agentes_olist_fase2.md`) e o mapeamento `UC-01..UC-09` / `PT-01..PT-16` dentro da documentação consolidada da Fase 3.
2. **Alinhar a demonstração ao vivo:** Revisar juntos o workflow no `n8n` + `simulador_interativo_triade_olist.html` (`16` casos determinísticos + `TESTE 1 Reativo` + `TESTE 2 Proativo` no Gemini) e o `roteiro_gravacao_video_e_slides_fase3.md`.
3. **Fechar Etapa 5 (Entrega):** Gravar o vídeo (até 5 min) $\rightarrow$ inserir o link em `relatorio_executivo_fase3.md` $\rightarrow$ recompilar `.odt`/`.pdf` $\rightarrow$ marcar o **PR `#5`** como *Ready for review* e concluir o merge na `master`.
