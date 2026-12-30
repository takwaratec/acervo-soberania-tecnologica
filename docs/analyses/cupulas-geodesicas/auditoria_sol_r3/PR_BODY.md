---
tipo_documental: instrumento-de-pesquisa
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
estado_documental: em-revisao-documental
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
versao: 1
data_revisao: 2026-12-15
---

FRENTE=CUPULAS-GEODESICAS

# Cúpulas geodésicas — pacote da auditoria externa (Sol), rodada R3

PR **de encaminhamento ao Sol**. O texto corrigido já está na `main` (merge de `29fbca92`, PR #230).
O que esta PR publica é o **pacote que o auditor consome** — brief, manifesto, material e os extratos
das cinco obras em disputa.

## Objeto

| | |
|---|---|
| arquivo | `docs/analyses/cupulas-geodesicas/17-cupulas-geodesicas-edicao-de-leitura.md` |
| cópia no pacote | `auditoria_sol_r3/material/PUBLICADO_prosa.md` |
| sha256 | `2eb2602ce1916b81…` |
| bytes | 135.440 |
| escopo | 34 obras, 134 ocorrências de citação, 167 unidades em 34 fontes |

## O que o Sol tem de testar

- **A1** — Sasahara e Pahuja são duas obras e cada número está na sua: `1,72 ± 0,35 MPa` (Sasahara, p. 52,
  com tratamento por bórax, seção 5.2, p. 40) e `0,59 → 2,17 MPa` (Pahuja, Tabela 4, p. 11, Sikadur-32 LP).
- **A2** — a Tabela 2 do Rusinque tem duas colunas: `τmax`, 11 fatias, média **3,69 MPa**; `τpro`, 4 leituras,
  média **3,78 MPa** (a linha "Media"). Refaça as duas somas a partir do extrato.
- **A3** — a Portaria IAP **59/2015** (revoga a 125/2009), art. 3º, § 1º: a exceção ao uso de produtos do
  processo de controle. **É a afirmação mais forte da rodada** e o texto afirma que ela autoriza o uso do colmo
  de ação de controle; confira se a letra sustenta e se o texto promete além dela.
- **A4** — Lao p. 2 impressa; e o nome **Sítio Geranium** (decisão do autor, contrária à grafia "Gerânio" que
  veio no parecer R2 e no texto da frente de bambu).
- **A5** — o que a auditoria interna Teco/R4 corrigiu depois do acatamento: uma segunda menção a 3,78 na seção
  das ligações de bambu, e uma definição atribuída à fonte que ela não dá.

## Rodada anterior

A R2 (`auditoria_sol_r2/`, `SUPERADO.md`) auditou `1315a143400afe8e…` e devolveu `CORRIGIR_ANTES`; **todos os
achados foram acatados** (`ACATAMENTO_SOL_R2_20261207.md` no material). Nenhum achado foi contestado.

## O que esta rodada não prova — declarado no manifesto

- correspondência de citação **contra o PDF** de todas as 34 obras: os binários estão no Drive; só as cinco em
  disputa têm extrato no pacote;
- integridade do binário no provedor: hash prova que o arquivo do Drive é o do disco, não que é a obra;
- vigência da Portaria 59/2015 depois de 2024: o Anexo 1 foi conferido no Guia do IAT de 2024;
- que as **5 unidades em REVISAR** estejam resolvidas — estão vedadas por decisão declarada.

## Onde estão as fontes

Custódia: `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/cupulas-geodesicas-fontes-20261206/`
— **25 objetos** declarados no ponteiro, incluindo o lote `correcoes-sol-r2-20261207/` (Pahuja, Sasahara,
Portaria 59/2015, Guia do IAT), com hash do provedor igual ao local nos quatro.

## Verificação desta PR

- `python3 scripts/validate_frontmatter.py` → `Erros: 0`;
- hashes do manifesto reconferidos contra os arquivos do pacote: 17 de 17;
- `objeto_sha256` dentro de `COBERTURA_CITACOES.json` igual ao sha de `PUBLICADO_prosa.md`.
