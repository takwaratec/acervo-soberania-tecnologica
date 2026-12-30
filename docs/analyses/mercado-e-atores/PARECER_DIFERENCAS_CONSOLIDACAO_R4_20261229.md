---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
versao: 1
homologacao_automatica: false
titulo: "Parecer de diferenças — Consolidação documental e autoral R4 (PR #574 + #578 + #579, F01–F16)"
data_revisao: 2026-12-29
responsavel_curadoria: Fabio Takwara
gaveta: mercado-e-atores
frente: MERCADO-E-ATORES
declaracao_ia: "parecer de diferenças produzido para auditoria da Editoria Geral e decisão soberana de Fabio Takwara; nenhuma homologação automática ou merge executados"
---

# Parecer de diferenças — Consolidação R4 (`MERCADO-E-ATORES`, F01–F16)

## 1. Genealogia e estratégia de integração

- **Base homologada preservada (`origin/main`):** `eae8dbbbc1c02d6842cfb83d198c1f8d264c777a` (merge do PR `#574`). `ATA_DE_HOMOLOGACAO_20261229.md`, `MEDICAO_AUDITORIA_SOL_V2_20261229.json` e `DOSSIE_MERCADO_E_ATORES_20261214.html` permanecem intactos.
- **Delta PR `#578` absorvido sem alterar branch alheia:** `84ce42e72bfa6d51e12d1b64625726ea01d55edc` (`editoria/mercado-e-atores-incremento-fichas-r4-20261229`, 10 arquivos).
- **Delta PR `#579` absorvido sem alterar branch anterior:** `6ea08db46086ceed8a4baea1baa16495971e97ac` (`antigravity/mercado-e-atores-fontes-primarias-20261229`, 4 arquivos — interseção vazia com `#578`).
- **Branch/worktree dedicada desta consolidação:** `antigravity/mercado-e-atores-consolidacao-r4-20261229` em `_worktrees/mercado-e-atores-consolidacao-r4-20261229`.
- **Escopo estrito:** exclusivamente `docs/analyses/mercado-e-atores/**`. Zero arquivos tocados em `docs/analyses/regulamentacao-lei-bambu/**` (`BAMBU-POLITICA`) ou em outras frentes.

## 2. Matriz de atendimento ponto a ponto (`F01–F16`)

| Item | Exigência do Parecer Consolidado (Editoria Geral, `#issuecomment-8201036892`) | Onde e como foi atendido |
|---|---|---|
| **F01** | Substituir medição de efeito da lei por investigação de percepções; Lima (2019) não estabelece causalidade | `index.md` (tabela de fontes) e `estado-da-arte-mercado-e-atores.md` (v3, seção de crédito/lei): explicitado que Lima (2019, p. 233) registra **percepções** dos entrevistados, sem estabelecer causalidade |
| **F02** | Comex: peso líquido pode incluir resinas/adesivos/polímeros; não mede biomassa; explicar 18 NCM vs. 11+6 | `comex-2020-2025-bambu-por-ncm.md` (v2, §2, §6 e §7.1), `index.md` e `estado-da-arte-mercado-e-atores.md` (v3): explicitado que 27.160 t é peso líquido de mercadoria (não biomassa), e que em 2025 houve 17 NCM com IMP positiva (11 transformados = 96,2% valor + 6 insumos = 3,8%) dentro dos 18 NCM do período (`4418.91.00` só EXP) |
| **F03** | Reconciliar referências às fichas homologadas com versões candidatas; preservar ata e snapshot `#574` | `ATA_DE_HOMOLOGACAO_20261229.md` intocada; `estado-da-arte-mercado-e-atores.md` (v3) e `index.md` (v2) marcados como `em-revisao-documental` com `versao_anterior` apontando para `eae8dbbb`; bibliografia da v3 separa base homologada `#574` de peças candidatas reconciliadas |
| **F04** | CAPADR: distinguir convidados, confirmação, presença efetiva e manifestações; 29 deputados não provam presença de todos os convidados | `ficha-camara-capadr-req-243-2025-audiencia-pnmcb.md` (v2, §2) e `estado-da-arte-mercado-e-atores.md` (v3): separados 29 deputados registrados (em dia de presença física dispensada, só Giovani Cherini falou), 16 expositores falantes (15 convidados + 1 intervenção do plenário), 2 confirmados sem fala (Anelizabete/RBB e José Ene) e 3 sem confirmação/fala (SEBRAE, MMA, MDIC) |
| **F05** | Custodiar e conferir integralmente o registro taquigráfico oficial do Evento `80452` (`escriba.../pdf/80452`), localizadores e condição de redação | Baixado, lido integralmente (23 pp.) e custodiado com leitura de retorno em `00_CUSTODIA_R4/mercado-e-atores-fontes-primarias-20261229/camara_audiencia_capadr_20251216_notas_taquigraficas_80452.pdf` (448.332 B, `sha256: 5326fa0f...`). Declarada a condição da p. 1 (*"Registro oficial sem redação final"*); declarações separadas de fatos verificados em `ficha-camara-capadr-req-243-2025-audiencia-pnmcb.md` (v2) e `REGISTRO_CUSTODIA_FONTES_PRIMARIAS_20261229.md` (v2) |
| **F06** | Crédito: distinguir previsão normativa, disponibilidade, reconhecimento/análise bancária, contratação e desembolso; não transformar relato em estatística | `fomento-credito-rural-camara-setorial-2024-2026.md` (v3, §2, tabela dos 5 degraus) e `estado-da-arte-mercado-e-atores.md` (v3): confrontados Pronaf Floresta/Eco (SAF/MDA, pp. 12–13, 16) e relato de Soledade/RS (p. 15) com a ausência de série estatística nacional de contratação e desembolso |
| **F07** | Custodiar e conferir os dois registros oficiais do INCRA (29/06/2026 e 23/11/2026); datas, números, alcance e vínculo com o acordo | Baixados, lidos e custodiados com leitura de retorno em `00_CUSTODIA_R4/mercado-e-atores-fontes-primarias-20261229/` (`sha256: f11bbdc8...` e `8ab68653...`). Conferidos: 5.792 famílias previstas (28 imóveis, 72,5 mil ha, ~R\$ 242 mi, 33 assentamentos = 31 MA + 2 PB); na PB formalizados PAs Arcanjo Belarmino (Portaria nº 2.056/2026, 3.756 ha, 500 famílias) e Orlando Bernardo (Portaria nº 2.060/2026, ~2.794 ha, 470 famílias) |
| **F08** | Distinguir acordo, adjudicação, destinação, assentamento implantado e situação dos antigos maciços de bambu | `grupo-joao-santos-pgfn-incra-terras-2026.md` (v3, §2, tabela de 5 estágios) e `estado-da-arte-mercado-e-atores.md` (v3): separados os 2 PAs implantados na PB dos 31 previstos sem portarias no MA e da ausência de matrícula/georreferenciamento/cobertura vegetal dos antigos bambuzais de Coelho Neto |
| **F09** | Delimitar ineditismo, representatividade, ausência de regulamentação e de documentos ao corpus e período; audiência de 2025 não prova situação de dez/2026 | Removido ineditismo em `ficha-camara-capadr-req-243-2025-audiencia-pnmcb.md` (v2); delimitada a audiência a 16/12/2025 e separada da situação jurídica de dez/2026 (reservada a `BAMBU-POLITICA`) em todas as peças atualizadas |
| **F10** | Caracterizar divergências econômicas entre atores (Ciprandi p. 9 vs. Korte p. 5) | `ficha-camara-capadr-req-243-2025-audiencia-pnmcb.md` (v2, §3.1) e `estado-da-arte-mercado-e-atores.md` (v3): contraposição explícita entre Guilherme Korte (tributar importados + isenção interna) e Carlos Ciprandi (discordância expressa: *"dar um tiro no pé"* sem cadeia formada; incentivo industrial/máquinas) |
| **F11** | Regulamentação como processo institucional e não apenas ausência de decreto; análise normativa aprofundada reservada a `BAMBU-POLITICA` | `ficha-camara-capadr-req-243-2025-audiencia-pnmcb.md` (v2, §3.2), `fomento-credito-rural-camara-setorial-2024-2026.md` (v3, §1) e `estado-da-arte-mercado-e-atores.md` (v3): incorporada a cronologia administrativa desde 15/09/2020 (p. 7), falas do MAPA (p. 8) e MDA (p. 22), remetendo a análise jurídica a `BAMBU-POLITICA` |
| **F12** | Separar instrumentos existentes de dependentes de regulamentação adicional; conferir Pronaf Floresta e barreiras bancárias (pp. 13–16) | `fomento-credito-rural-camara-setorial-2024-2026.md` (v3, §2), `ficha-camara-capadr-req-243-2025-audiencia-pnmcb.md` (v2, §3.3) e `estado-da-arte-mercado-e-atores.md` (v3): conferidos pp. 12–17 e 22 (Pronaf Floresta/Eco, Grupo A/B, barreiras bancárias, MCTI/Finep) |
| **F13** | Diferenciar representação institucional, interlocução parlamentar, mandato representativo e quadro social; sem inferir legitimidade por convite/seguidores | `ficha-camara-capadr-req-243-2025-audiencia-pnmcb.md` (v2, §2), `raio-x-entidades-bambusc-bambubr-rbb.md` (v2, §8), `index.md` (v2) e `estado-da-arte-mercado-e-atores.md` (v3) |
| **F14** | Reconciliar `#578` e `#579` e absorver na síntese autoral v3 sem colagem de fichas, preservando voz de Fabio Takwara | `estado-da-arte-mercado-e-atores.md` (v3 candidata, `em-revisao-documental`): prosa integrada e autoral assinada por Fabio Takwara, distinguindo fatos, declarações, interpretações e hipóteses |
| **F15** | Revisão da síntese de `BAMBU-POLITICA`: fora do escopo de escrita | Respeitado integralmente: zero arquivos tocados em `docs/analyses/regulamentacao-lei-bambu/**` |
| **F16** | Preparar na gaveta Mercado links para objetos canônicos e matriz de subsídios à Política (sem editar outra gaveta nem duplicar custódia) | Criado [SUBSIDIOS_CRUZADOS_BAMBU_POLITICA_20261229.md](SUBSIDIOS_CRUZADOS_BAMBU_POLITICA_20261229.md) com matriz S01–S08 (`Fonte | Localizador | Achado | Limite | Implicação`) e ponteiros únicos para `00_CUSTODIA_R4` |

## 3. Peças mantidas em revisão e selos de custódia

- Nenhuma peça foi promovida automaticamente a `homologado-documentalmente`.
- `verbas-progrupos-ifb-unb.md`, `bioenergia-industrial-bambu-mato-grosso-fs.md`, `normalizacao-abnt-iso-inbar-mercado-bambu.md`, `broto-de-bambu-p5.md` e todas as peças atualizadas nesta consolidação permanecem em `em-revisao-documental` até conferência da Editoria Geral e ato soberano de Fabio Takwara.
- **Edição HTML de leitura:** gerada exclusivamente para a nova versão candidata (`LEITURA_ESTADO_DA_ARTE_MERCADO_E_ATORES_V3_CANDIDATA.html`), preservando intacto o `DOSSIE_MERCADO_E_ATORES_20261214.html` histórico, em conformidade com o item 8 do GOAL transversal.
