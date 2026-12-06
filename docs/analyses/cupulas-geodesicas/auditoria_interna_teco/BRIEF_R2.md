---
tipo_documental: instrumento-de-pesquisa
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
estado_documental: em-revisao-documental
responsavel: Fabio Takwara
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
versao: 1
data_revisao: 2026-12-04
---

# BRIEF R2 — confirmação das quatro correções

Você auditou a v9 e reprovou com `CORRIGIR_ANTES`. **Os quatro apontamentos procederam, e eu os aceitei todos.** Esta rodada trata **só deles**. Não reabra o resto: A2 já está `CONFIRMADO` e os furos 07, 10 e 28 já estão `CONFIRMADO`.

## O que foi corrigido

**T-1 (grave) — furo 09 sobrevivia no glossário.** Você escreveu: o corpo esclarece tensão em flexão, mas o glossário diz "Dizer que um material resiste 1,75 MPa é dizer que suporta cerca de 17,5 kg em cada centímetro quadrado". Era o mesmo defeito que eu já tinha corrigido no corpo. **Terceira vez que corrijo o corpo e esqueço o glossário.** O verbete `Tensão (σ)` agora diz que a tensão vem de ensaio com geometria própria e que converter MPa em carga pontual é erro de leitura que este texto já cometeu. O verbete `Resistência à flexão` passou a dizer **tensão de ruptura em flexão**.

**T-1b — furo 06 sobrevivia no glossário.** O verbete `Abertura central` dizia "50% do telhado". Agora diz que 50% é a **razão entre diâmetros (0,20 m / 0,40 m)** e que a área removida é **25%**.

**T-3 — cobertura inflada no metadado.** O frontmatter dizia "98 de 124 âncoras medidas contra unidade". Agora diz: **52 com unidade na página citada, 46 com unidade apenas na mesma fonte em outra página, 26 sem unidade**. Não há mais nenhum lugar do texto que chame 98 de "medidas", porque 98 é a soma de duas categorias diferentes.

**T-4 — gramática.** "Eles construiu" → "A equipe construiu".

## O que você deve verificar

Compare `PUBLICADO_prosa.md` com o que você leu na rodada anterior. Especificamente:

1. **Verbete `Tensão (σ)`** — ele ainda permite ler que 1,75 MPa equivale a 17,5 kg apoiados num centímetro quadrado? Se sim, `AINDA_VIVO`.
2. **Verbete `Abertura central`** — ainda diz "50% do telhado" ou equivalente? Se sim, `AINDA_VIVO`.
3. **Frontmatter e seção de corpus** — existe ainda algum lugar que apresente 98 como âncoras medidas na página citada? Varra o arquivo inteiro, não só o frontmatter.
4. **Varredura por conceito** — eu já falhei três vezes varrendo por frase. Procure você, por conta própria, qualquer afirmação sobre **tensão/carga pontual**, **50% de abertura** e **cobertura de âncoras** que contradiga as correções acima. É o ângulo em que eu me mostro não confiável, e sua leitura vale mais que o meu regex.

## Formato

```
T1 = FECHADO | AINDA_VIVO
   onde: <linha, se vivo>
T1b = FECHADO | AINDA_VIVO
T3 = FECHADO | AINDA_VIVO
T4 = FECHADO | AINDA_VIVO
NOVOS: <achado novo, ou "nenhum">
VEREDITO = APTO_PARA_AUDITORIA_EXTERNA | CORRIGIR_ANTES
```

Se você encontrar contradição que não está nesta lista, traga — mas não reabra o que já declarou `CONFIRMADO`.

Menos de 250 palavras.
