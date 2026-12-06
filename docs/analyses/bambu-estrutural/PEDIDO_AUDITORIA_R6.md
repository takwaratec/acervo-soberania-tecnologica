---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Pedido de auditoria externa: artigo didático de bambu estrutural, versão 10"
gaveta: bambu-estrutural
data_redacao: 2026-12-05
responsavel_curadoria: Fabio Takwara
autoridade: "Fabio Takwara, autor deste acervo, que responde por ele."
publico: "auditor externo sem acesso ao disco do autor"
---

# Pedido de auditoria externa — bambu estrutural, versão 10

## 1. O que você recebe

- **Repositório:** `https://github.com/takwaratec/acervo-soberania-tecnologica`
- **Branch:** `hermes/bambu-v91-residuos-acv-20261205`
- **Entrada do pacote:** `docs/analyses/bambu-estrutural/AUDITORIA_SOL_BAMBU-ESTRUTURAL_MANIFEST_R6_fcf1d12e.json`, ao lado da resposta de hashes. O manifesto nomeia o commit do conteúdo.
- **Leia o instrumento antes do objeto:** `docs/analyses/bambu-estrutural/INSTRUMENTO_AUDITORIA.md`
- **Os PDFs:** pasta em leitura, `TakwaraTec_Acervo/00_CUSTODIA_R4/bambu-estrutural-auditoria-sol-20261205/pdf/` — 37 arquivos, todos com `sha256` no manifesto.

## 2. A pergunta

As afirmações do artigo didático de bambu estrutural são sustentadas pelas fontes que ele indica, com a força com que são feitas, e o que não está medido está declarado como tal?

Seis blocos, cada um com veredito próprio. Os critérios de aceite estão no instrumento, seção 4.

## 3. O que mudou nesta versão

Esta rodada audita a **versão 10**. A diferença em relação à anterior não é de conteúdo científico: é de natureza do documento. O texto passou por uma passagem editorial que separou a obra destinada ao leitor dos bastidores de sua produção.

Saíram do corpo: histórico de versões, contagens de fichas e de conferências, referências a commits e manifestos, relato de aquisição de documentos, repetição das advertências metodológicas e as construções que falavam sobre o próprio texto.

Ficaram: os resultados, as divergências entre pesquisas, as limitações que mudam a interpretação de um número, as hipóteses, as perguntas abertas e a experiência de campo.

A citação passou de chave interna da ficha para autor e ano, apontando para a entrada da bibliografia. Cinco obras citadas no corpo não tinham entrada na lista e entraram; a lista passou de 46 para 50 entradas.

**A pergunta que interessa a esta rodada, e que só você pode responder:** a passagem editorial removeu alguma coisa que o leitor precisava para não ler o número errado? Rigor e clareza podem colidir, e onde colidirem eu quero saber.

## 4. O que o autor já sabe que está fraco

1. **O registro de conferência mede se a página aparece na ficha — não se a fonte sustenta a conclusão.** A segunda pergunta é sua.
2. **45 fichas da gaveta não declaram `hash_sha256` no front matter**, 37 por não apontarem fonte em disco. Dívida de forma, declarada no manifesto.
3. **As fotografias originais da trajetória não estão no pacote** de custódia autoral.
4. **Os 23 PDFs originais dos Anais** seguem por baixar; existe a transcrição integral.
5. **Cinco entradas da bibliografia não têm ficha científica** — dois textos do autor, uma ficha de fabricante e duas obras lidas em resumo. A seção 7A do instrumento declara o regime de cada uma.
6. **Três fontes citadas não têm ficha de acervo** e ficam declaradas no registro de conferência.

## 5. O que veta, e o que não veta

**Veta a publicação:** afirmação numérica cuja fonte não a contém; atribuição a espécie, ensaio ou condição diferente da que a fonte declara; conclusão mais ampla que a evidência; e — nesta rodada — **limitação científica removida cuja ausência mude a leitura de um número**.

**Não veta:** divergência de arredondamento; diferença de régua de contagem (declarada no instrumento); forma de citação; e limite de material declarado.

## 6. Como responder

- veredito por bloco, com o bloco nomeado;
- achados numerados, cada um com localização — arquivo e linha, ou citação literal. Achado sem localização não conta;
- **o que você tentou conferir e não conseguiu**, com o motivo;
- se a versão 10 ficou mais legível sem perder rigor, ou se perdeu rigor para ficar legível — em uma frase.

`aprovado com ressalva` é resposta aceitável. `parece bom` não é.

---

## Nota da rodada

O pacote desta rodada foi refeito depois da última alteração substancial do artigo, que é a passagem de estilo. O `alvo_commit` do manifesto, `a2fe5bf8`, é o último commit que mudou os bytes auditados. Duas correções anteriores na mesma branch foram incorporadas por merge da `main`, e a base medida é a `main` de `ac199dd0`.
