---
tipo_documental: instrumento-de-pesquisa
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
estado_documental: em-revisao-documental
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
versao: 1
data_revisao: 2026-12-07
---

# Cúpulas geodésicas — pacote da auditoria externa (Sol), rodada R2

PR **de encaminhamento ao Sol**. Não é entrega de conteúdo novo: o conteúdo já está na `main` desde
`fefad48c` e vem das rodadas anteriores. O que esta PR publica é o **pacote que o auditor externo consome** —
brief, manifesto, material de consulta e a peça de leitura como objeto.

## Objeto da auditoria

| | |
|---|---|
| arquivo | `docs/analyses/cupulas-geodesicas/17-cupulas-geodesicas-edicao-de-leitura.md` |
| cópia no pacote | `auditoria_sol_r2/material/PUBLICADO_prosa.md` |
| sha256 | `1315a143400afe8e…` |
| bytes | 130.940 |
| escopo | 33 obras, 132 ocorrências de citação, 161 unidades em 33 fontes |

## O que o Sol tem de testar

Cinco afirmações, cada uma com veredito próprio exigido, e o brief permite contradizer em maiúsculas:

- **A1** — a cobertura de 132 citações de 33 obras, e se o mapa de cobertura a demonstra;
- **A2** — as quatro correções de hoje: Sasahara (número de terceiro trocado pelo próprio), Harries
  (percentuais que não existem no manual), Abanoz (p. 264 → 265), Lao (p. 2 → p. 1 impressa);
- **A3** — se a retirada da ancoragem do próprio autor deixou afirmação órfã no capítulo II;
- **A4** — se a fonte que declara não ter concluído virou evidência de eficácia em algum ponto;
- **A5** — a aritmética declarada de Rusinque (3,78 declarado × 3,69 calculado).

**As de A2 são afirmações de ausência**, e o brief as marca como o ponto mais frágil do documento: dizer que
uma fonte *não* diz algo é mais fácil de errar que dizer que ela diz.

## O que esta rodada não prova — declarado no manifesto

- correspondência de citação **contra o PDF**: os binários estão no Drive, não no pacote;
- integridade do binário no provedor: hash prova que o arquivo do Drive é o do disco, não que é a obra;
- que as **5 unidades em REVISAR** estejam resolvidas — estão vedadas por decisão declarada, não pendentes.

## Por que há um mapa de cobertura nesta PR

A auditoria interna de hoje (Teco R3, `gpt-6-luna`, nível high) reprovou o texto com um achado procedente: eu
afirmava cobertura total e **nenhum artefato publicado a demonstrava**. O índice traz total por fonte, mas não
ligava obra citada a arquivo de unidades. `material/COBERTURA_CITACOES.json` é a correção — cada ocorrência
resolvida por `citacoes.json → slug → arquivo`, com o sha256 do objeto medido.

Verificado antes de publicar: os 7 hashes do pacote batem entre si, o `objeto_sha256` dentro do mapa é o sha do
`PUBLICADO_prosa.md`, e a contagem de arquivos do manifesto foi corrigida de 8 para 10 **depois de medida** —
o defeito exato que este pacote existe para não ter.

## Onde estão as fontes

Custódia declarada: `gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/cupulas-geodesicas-fontes-20261206/`
— **21 objetos, e o ponteiro declara os 21**. Lotes: raiz (5, incluindo os dois manifestos), `originais-obtidos-20261207`
(6, incluindo o Rusinque integral de 70 p.), `lacunas-fechadas-20261207` (10), gavetas antigas (3).

O ponteiro foi fechado contra a medição do provedor (`rclone lsjson -R` + `hashsum`) nesta rodada: antes dele,
declarava 15 de 21 — e o manifesto deste pacote afirmava 21. Os três objetos verificáveis por hash local batem
com o provedor. A conferência de reabertura foi feita antes sobre o `seixas-2024-tese.pdf` (174 p., páginas 149
e 162 conferidas).

## Gates

```
ANCORAS=113  PAGINA_EXATA=68  POR_FONTE=45  SEM_UNIDADE=0  →  PASS_PARCIAL
escopo do diff: TOTAL_NO_DIFF=11  DENTRO=11  FORA=0  →  PASS
```

`PASS_PARCIAL` e não `PASS`: o gate mede cobertura de âncoras, não correspondência de citação. Está declarado
no brief e no manifesto.

FRENTE=CUPULAS-GEODESICAS
