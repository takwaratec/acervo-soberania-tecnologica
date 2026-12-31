---
schema: ACERVO_INSTRUMENTO_AUDITORIA_R1
titulo: "Instrumento de auditoria externa — perfil autoral canônico (ORCID, Zenodo e ALMANAKÊ TAKWARA)"
gaveta: visao-do-autor
frente: MTCC-MEMORIA-AUTORAL
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
manifest_id: VISAO-DO-AUTOR-PERFIL-AUTORAL-SOL-20261229-R1
auditor_destinatario: GPT-Sol (auditor externo)
responsavel_curadoria: Fabio Takwara
assistencia_documental: "agente de IA, sujeito a revisão humana"
data_revisao: 2026-12-29
---

# Instrumento de auditoria externa — perfil autoral canônico (R1)

**Para:** auditor externo (Sol).  
**Frente:** `MTCC-MEMORIA-AUTORAL` (`takwaratec/acervo-soberania-tecnologica`).  
**Objeto:** ficha canônica `docs/analyses/visao-do-autor/perfil-autoral-orcid-zenodo-almanake.md`, preparada para unificar o perfil público de **Fabio Takwara** no ORCID (`0000-0001-8815-3885`), no Zenodo e no ALMANAKÊ TAKWARA.

## 1. O que se pede

1. **Aderência editorial e identitária (Manual de Redação `R1.3`):** a assinatura pública contemporânea é exclusivamente `Fabio Takwara`, com `Fabio Fernandes Resck` restrito ao campo histórico (*Also known as*), usando **ativista ambiental** (sem "militante") e sem marcas de bastidor na prosa pública?
2. **Paridade PT/EN e honestidade epistemológica:** a biografia em inglês mantém paridade 1:1 com a versão em português, sem inflar títulos, vínculos institucionais, certificações ou resultados técnicos?
3. **Privacidade e custódia (zero PII):** o documento público está livre de dados civis sensíveis (RG, CPF, endereço residencial, telefones) e passagens íntimas dos originais privados, mantendo os 4 PDFs fora do Git?
4. **Integridade de escopo R4:** o delta respeita estritamente `docs/analyses/visao-do-autor/**`, preserva intacto o pacote selado `docs/analyses/visao-do-autor/auditoria_sol_r1/**` (PR #411) e não antecipa revisão dos sete Cadernos?
5. **Transparência de divergências:** as inconsistências de datas encontradas nos currículos históricos (`2011` vs. `2012`, `2004` vs. `2005`, `1999` vs. `1990`) estão declaradas sem reescrever os originais?

## 2. Onde está o material

| Artefato | Caminho | Função |
|---|---|---|
| Ficha canônica do perfil | `docs/analyses/visao-do-autor/perfil-autoral-orcid-zenodo-almanake.md` | Objeto principal da auditoria |
| Manifesto do pacote | `docs/analyses/visao-do-autor/auditoria_sol_perfil_r1/MANIFESTO_AUDITORIA_SOL_PERFIL_AUTORAL_R1.json` | Bytes e `sha256` medidos do artefato público e hashes de referência das 4 fontes privadas locais |
| Este instrumento | `docs/analyses/visao-do-autor/auditoria_sol_perfil_r1/INSTRUMENTO_AUDITORIA_SOL_PERFIL_AUTORAL_R1.md` | Escopo, limites e perguntas fechadas |

## 3. Limites declarados (Regimento R4, Seção 9.2)

- **Fontes privadas locais (`P01`–`P04`):** os quatro PDFs de currículo/portfólio pertencem à custódia privada local do autor e contêm dados pessoais civis; **não** estão no repositório público. O auditor remoto não consegue lê-los diretamente e deve distinguir explicitamente o que foi verificado no repositório (texto, paridade, privacidade, escopo, coerência interna) do que permanece condicionado à conferência local de custódia privada.
- **Atos reservados ao soberano:** esta rodada não altera perfis online no ORCID/Zenodo, não publica no `TakwaraTec-Acervo-Web`, não faz merge e não homologa automaticamente o texto.

## 4. Como reproduzir a conferência de integridade

```bash
python3 - <<'EOF'
import json, hashlib, pathlib
m = json.load(open('docs/analyses/visao-do-autor/auditoria_sol_perfil_r1/MANIFESTO_AUDITORIA_SOL_PERFIL_AUTORAL_R1.json'))
for item in m['artefatos_publicos']:
    b = pathlib.Path(item['path']).read_bytes()
    assert len(b) == item['bytes'], f"bytes mismatch: {item['path']}"
    assert hashlib.sha256(b).hexdigest() == item['sha256'], f"sha256 mismatch: {item['path']}"
print('OK', len(m['artefatos_publicos']), 'artefato(s) conferido(s)')
EOF
```

## 5. Perguntas fechadas (responda uma linha cada)

- **Q1.** O hash e o tamanho de `perfil-autoral-orcid-zenodo-almanake.md` conferem com o manifesto? `SIM`/`NAO`.
- **Q2.** Assinatura única `Fabio Takwara`, termo `ativista ambiental`, ausência de marcas de bastidor e paridade PT/EN estão conformes ao Manual de Redação `R1.3`? `SIM`/`NAO` + apontamento se houver.
- **Q3.** Há qualquer vazamento de PII (RG, CPF, endereço, telefone) ou alegação inflada de vínculo/validação técnica? `NAO` ou `SIM` + linha exata.
- **Q4.** O que não pôde ser verificado remotamente (ex.: leitura direta dos PDFs privados `P01`–`P04`), declarado explicitamente?
- **Q5.** Veredito: `APROVADO` / `APROVADO COM RESSALVAS` / `DEVOLVIDO`.
