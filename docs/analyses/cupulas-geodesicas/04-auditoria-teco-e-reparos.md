---
schema: ACERVO_RELATORIO_AUDITORIA_R1
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
titulo: "Auditoria interna Teco da consolidação do corpus — veredito e reparos"
data_revisao: 2026-11-28
---

# Auditoria interna — veredito `REPLANEJAR` e o que foi reparado

**Auditor:** Teco (`codex exec --sandbox read-only`), autoridade explícita para reprovar
**Brief:** `~/.hermes/cache/scratch/brief_teco_cupulas.txt` · **Log:** `parecer_teco_cupulas.log`
**Objeto:** os 4 documentos da gaveta + os 2 binários recuperados
**Resultado bruto:** 14 alvos — **9 SUSTENTA · 4 PARCIAL · 1 REFUTA** · veredito global **REPLANEJAR**

---

## 1. Os dois bloqueantes

### B1. Os códigos de endpoint da herança estão deslocados em relação ao catálogo

Verificado e confirmado. A partir de González-Avilés, **toda a série está +1**:

| ficha | código na ficha | ID no catálogo |
|---|---|---|
| González-Avilés 2024 | A05 | **A06** |
| Velasco Vega | A06-S1 | **A07** |
| Mncwango 2019 | A07 | **A08** |
| FEMA P-361 2021 | A08 | **A09** |

E `A03` significa **coisas diferentes** nos dois lados: na ficha é **Park 2022** (vento); no catálogo
é **"The First Monolithic Dome", 1976**. Mesmo código, duas obras.

**Causa:** quando `A03-S1` e `A04-S1` entraram como suplementares, o catálogo não foi renumerado, mas
as fichas seguintes foram nomeadas pela **posição na fila de leitura**.

**Reparo:** criado `03-cruzamento-fonte-ficha.md`, com o mapa completo e a regra que passa a valer —
**a identidade da obra é autor + ano + DOI/versão; o código é proveniência, nunca identidade.**

### B2. Faghih são duas publicações, tratadas como uma

- **WREC 2011**, DOI `10.3384/ecp110571946` — é o que a ficha pública descreve
- **Energy and Buildings**, DOI `10.1016/j.enbuild.2011.01.002` — é o que o catálogo registra
- o próprio registro privado chama a WREC de **precursora/paralela**, não de versão do registro

**Reparo:** declarado que **se ficham as duas**, com nota de relação, e que a que sustenta a
afirmação de projeto é a do periódico.

---

## 2. Os quatro parciais, e o que cada um virou

| alvo | o que o Teco mediu | reparo |
|---|---|---|
| **5. as 8 fichas em `fundamentos/`** | os 8 caminhos existem e conferem; mas Park e Faghih não têm correspondência simples com a linha de catálogo | resolvido por `03-cruzamento-fonte-ficha.md` |
| **6. Velasco e Park não encontrados** | **Park NÃO está ausente** — está em `fundamentos/` sob slug de autor. Só **Velasco** é ausência real | corrigido em `00-relatorio` |
| **11. edição vigente do Burleigh** | existe compilação até 2026-01-01, **mas há emendas aprovadas em 02/11/2026**, com PDF próprio de 35 páginas. Vigência consolidada **não confirmada** | qualificado em `02-recuperacao` |
| **12. registro da frente** | `repo` é slug, `correcoes[]` explicável, gaveta no catálogo. Mas o `write_scope` inclui também a custódia privada, "portanto não é exatamente só a gaveta pública" | **não é defeito** — o escopo de frente do R4 tem duas metades por desenho: a gaveta pública e a extração privada. Mantido |

---

## 3. O alvo REFUTADO — e o erro é meu

**"29 fontes em seis blocos", com a tabela somando 30.** Medi: o catálogo tem **29 linhas**, e os
blocos são **A=3, B=4, C=4, D=5, E=6, F=7**. Eu escrevi **B=5** e a tabela passou a somar 30.

**Reparo:** corrigido para B=4 em `00-relatorio`. Erro pequeno em número, mas o tipo de erro que
importa: **uma tabela que soma diferente do total declarado é a assinatura de contagem não medida.**

---

## 4. O que o Teco confirmou e não era óbvio

Não é cortesia — é o que dá confiança ao resto:

- **917 arquivos / 317 MB:** confirmado por `find -type f` e `du -sh`. **Com uma precisão que eu não
  tinha:** são 916 sem o `.DS_Store`, e a soma lógica é **329.972.713 bytes** — o "317 MB" é `du`
  arredondado. O relatório não declarava a base.
- **Os 2 placeholders:** 481 bytes começando com `<HTML` e 95 bytes começando com `Acces`. Exatos.
- **Zenodo:** busca ampliada a **todos** os arquivos da pasta, **incluindo ocultos e conteúdo
  binário** — zero ocorrências. O "não existe DOI" se sustenta contra uma busca mais dura que a minha.
- **ICC 500:** 1.444.871 bytes, 19 páginas, sha256 idêntico, página 1 diz o que o nome promete.
  Ressalva dele: os metadados identificam **AECOM** como autor, e a cópia municipal não foi comparada
  byte a byte com a oficial da FEMA.
- **Burleigh 2016:** 853.089 bytes, 216 páginas, sha256 idêntico, e a cláusula dos **900 sq ft
  confere literalmente na página 20** após normalizar quebras. E **confirmou** que `dome`/`geodesic`/
  `spherical` não aparecem como palavra completa — cinco ocorrências de `dome`, todas dentro de
  `domestic`.
- **`validar_gaveta`:** reproduziu o teste. Com caminho de filesystem → `[]` (inerte); com slug +
  gaveta inexistente → **recusa**. O defeito que eu corrigi era real, e o controle negativo era a
  prova certa.
- **Frontmatter:** 0 erros, e **nenhum dos quatro documentos da gaveta** entre os 50 avisos.

---

## 5. O que o Teco não conseguiu verificar — e fica declarado

- O **texto consolidado depois das emendas de novembro de 2026** do Burleigh, e se elas tocam os
  900 sq ft
- A **titularidade externa** do ORCID `0009-0002-6044-2583` (só confirmou que o rascunho declara)
- Se a **cópia municipal do ICC 500 é idêntica** à oficial da FEMA
- A **origem histórica** da renumeração dos códigos — a divergência está medida, a causa não

---

## 6. Estado depois dos reparos

| item | estado |
|---|---|
| bloqueantes | **2 de 2 reparados** — mapa de identidade criado; Faghih separado em duas versões |
| refutado | **reparado** — contagem por bloco corrigida |
| parciais | **3 de 4 reparados**; o 4º (write_scope com duas metades) não é defeito |
| veredito desta rodada | **não homologado.** O `REPLANEJAR` do Teco vale até a próxima passada sobre o mapa de identidade |
| o que falta para reauditar | reconciliar o catálogo mestre (renumerar ou declarar sinônimo) e comparar o conteúdo das duas versões de Faghih |
| **PDF de Park renomeado** | **feito** em 28/11 — `A03-S1_Park_2022_...pdf`, `sha256` idêntico. Ver `05` |
| **as duas versões de Faghih** | **decididas** — ficham-se as duas; periódico sustenta, WREC é precursora documentada |

**Regra que fica:** *replanejar* não é recomeçar do zero. É **produzir o mapa que faltava** e
reavaliar **só as afirmações que dependem dele** — que é exatamente o que `03-cruzamento-fonte-ficha`
faz.
