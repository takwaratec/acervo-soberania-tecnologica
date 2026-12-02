---
tipo_documental: norma-ou-regulamento
titulo: "Lei 12.305/2010 (PNRS): define resíduo sólido incluindo líquidos, e não nomeia bambu"
ano: 2010
jurisdicao: Brasil
norma: "Lei nº 12.305, de 2 de agosto de 2010"
estado_documental: em-revisao-documental
homologacao_automatica: false
versao: 1
data_revisao: 2026-11-24
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
gaveta: boro
frente: BORO

fonte_lida: "_privado/governanca-operacional/extracoes/boro/fontes_novas/br_limbo/Lei_12305_2010_PNRS.html"
hash_sha256: "e2b7bff3b974f746caddd9544f8eac2c8287c0804eb0752484c434ffca51b378"
fonte_bytes: 148676
custodia_local: "/Users/fabiotakwara/Documents/GitHub/acervo-soberania-tecnologica/_privado/governanca-operacional/extracoes/boro/fontes_novas/br_limbo/Lei_12305_2010_PNRS.html"
hash_verificado_em: "2026-11-28"
fonte_primaria: HTML oficial capturado de planalto.gov.br em 2026-11-24, 148.676 b, sha256 e2b7bff3b974f746
---

# PNRS: a lei-quadro que alcança o banho, mas não nomeia o bambu

> **Síntese.** A Política Nacional de Resíduos Sólidos define resíduo sólido de forma
> ampla, **incluindo líquidos cujo lançamento em rede ou corpo d'água seja inviável** —
> o que alcança o banho de tratamento com boro. Mas a lei **não menciona bambu nem
> madeira nenhuma vez** em 64.938 caracteres de texto.

## 1. A definição que resolve a dúvida do banho

**Art. 3º, XVI** (texto integral custodiado):

> *"resíduos sólidos: material, substância, objeto ou bem descartado resultante de
> atividades humanas em sociedade, a cuja destinação final se procede, se propõe proceder
> ou se está obrigado a proceder, nos estados sólido ou semissólido, bem como gases
> contidos em recipientes e **líquidos cujas particularidades tornem inviável o seu
> lançamento na rede pública de esgotos ou em corpos d'água**, ou exijam para isso
> soluções técnica ou economicamente inviáveis"*

**Consequência:** o efluente do banho de boro **não escapa da lei por ser líquido**. Se
não pode ir para a rede nem para o corpo d'água, é resíduo sólido para todos os efeitos.

## 2. Verificação de ausência (com controle positivo)

Varredura no texto integral (64.938 caracteres), em 2026-11-24:

| Termo | Ocorrências |
|---|---|
| **bambu** | **0** |
| **madeira** | **0** |
| preservad- | 0 |
| tratada | 0 |
| cisterna | 0 |
| lixivia | 0 |
| agrotóxico | 1 |
| domiciliar | 4 |
| perigoso | 25 |

**Controle positivo** — termos que deveriam existir e existem, provando que a extração
funcionou: **Sisnama 32**, **SNVS 21**, **municipal 36**.

**Armadilha de leitura, registrada.** O HTML custodiado da Lei 12.305 está em **Latin-1**, não em
UTF-8: lido como UTF-8, a busca por "resíduo" devolve **0** e a extração parece vazia — que é
precisamente o resultado que a ficha quer demonstrar, mas pelo motivo errado. Lido corretamente, o
termo aparece **249 vezes** e "líquidos" **1**. Uma ausência produzida por erro de decodificação é
idêntica a uma ausência real: sem o controle positivo, o número falso passaria.

**A ausência é de listagem, não de avaliação.** A lei não isenta o bambu: ela sequer o
considera como categoria.

## 3. Os quatro sistemas (art. 2º) e o que o art. 13 equipara

Normas a serem observadas vêm de quatro sistemas: **Sisnama** (meio ambiente), **SNVS**
(vigilância sanitária), **Suasa** (sanidade agropecuária) e **Sinmetro** (metrologia).
Nenhum deles é designado especificamente para bambu tratado.

**Classificação por origem (art. 13):** resíduos **domiciliares** são os de atividades
domésticas em residências urbanas. Apara de bambu tratado gerada em casa **cai nessa
classe** — e a lei permite ao município equiparar resíduos não perigosos aos domiciliares
(art. 13, parágrafo único), o que na prática significa coleta comum.

## 4. Avaliação crítica

**A força:** a definição do art. 3º, XVI é generosa e resolve o argumento "é líquido, logo
não é resíduo". Isso é decisivo para o capítulo do boro.

**O limite:** a lei é **quadro**, não disciplina de material. Ela não diz o que fazer com
apara de bambu tratado, não fixa destinação e não atribui fiscalização por material — só
por sistema.

**O que não se pode concluir desta ficha:** que haja "vazio normativo" absoluto. O que há
é **norma geral aplicável + ausência de disciplina específica**. A distinção importa
porque "vazio" é conclusão mais forte do que a fonte sustenta.
## 5. O que esta obra não autoriza concluir

- **Não autoriza dizer que a lei trata do bambu.** O termo não aparece uma vez sequer; a lei não cria
  categoria, regime nem obrigação por material vegetal.
- **Não autoriza dizer que a lei isenta o bambu.** Ausência de menção não é isenção nem permissão: é
  silêncio sobre a espécie.
- **Não autoriza usar o art. 13, parágrafo único, como equiparação geral.** Ele é restrito à alínea
  **"d"** (comercial/serviços); resíduo de construção e demolição é alínea **"h"**.
- **Não autoriza atribuir competência por material.** A lei distribui competência por **sistema**
  (Sisnama, SNVS, Suasa, Sinmetro — art. 2º) e por ente; não existe órgão "do bambu tratado".
- **Não autoriza concluir "vazio normativo absoluto".** A definição do art. 3º, XVI mais a
  responsabilidade do gerador dão norma geral aplicável — o que o vácuo é de **sujeito**, não de
  regra.

