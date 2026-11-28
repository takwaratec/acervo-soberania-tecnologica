# Brief — ficha de obra do Acervo HIS/ATHIS (R4)

Você recebe **uma obra** já extraída, com todo o texto dividido em unidades numeradas, cada uma com
página e com a decisão que o motor de curadoria tomou sobre ela. Sua tarefa é escrever **a ficha dessa
obra**, em JSON, com cada afirmação presa a uma unidade.

## Entrada

Um ou mais arquivos `.md`. Cada unidade aparece assim:

```
## <slug>:u0123 · p.45 · ACEITA · PERCENTUAL · unidades habitacionais · %
<texto literal do parágrafo>
```

- `ACEITA` — o motor reconheceu uma medida: variável e unidade estão nomeadas.
- `EXCLUIDA` — o número do parágrafo não mede nada (lei, artigo, página, figura) ou é percentual sem universo.
- `REVISAR` — parágrafo sem número tipado; o papel semântico não foi decidido.

Leia **todas** as partes da obra antes de escrever. Não amostre.

## Saída: um JSON

```json
{
  "obra": "<slug>",
  "titulo": "título como está na obra",
  "autoria": "Sobrenome, Nome; ...",
  "ano": 2024,
  "tipo": "tese | dissertação | artigo | livro | capítulo | relatório | norma | outro",
  "veiculo": "programa, revista ou instituição",
  "doi_ou_url": "só se a obra declara; senão null",
  "tese": "uma frase: o que a obra sustenta",
  "objetivo": "o que ela se propôs a fazer",
  "metodo": "como ela fez, em 2 a 4 linhas",
  "corpus_da_obra": "o que ela examinou (casos, obras, entrevistas, documentos)",
  "achados_quantitativos": [
    {"claim": "frase afirmativa, em português claro",
     "unidade_id": "<slug>:u0123", "pagina": 45,
     "valor": "561", "variavel": "palafitas removidas",
     "unidade_de_medida": "palafitas", "denominador": null}
  ],
  "achados_qualitativos": [
    {"claim": "frase afirmativa", "unidade_id": "<slug>:u0456", "pagina": 78}
  ],
  "limites_declarados_pela_obra": ["o que a própria obra reconhece como limite"],
  "claims_que_nao_podem_ser_feitos": [
    "afirmação tentadora que a obra NÃO sustenta, e por quê (ex.: generalizar de um caso para o país)"
  ],
  "pertinencia": {"escopo": "ATHIS | HIS | ATER | outro", "justificativa": "por que entra ou por que é limítrofe"}
}
```

## Regras duras

1. **Toda afirmação precisa de `unidade_id` e `pagina`.** Sem isso, não entra.
2. **Achado quantitativo só de unidade `ACEITA`**, e o `valor` tem de aparecer literalmente no texto
   daquela unidade. Se o número não está lá, não é achado daquela unidade.
3. **Nunca invente** título, ano, autoria, DOI, instituição ou número. Se a obra não declara, `null`.
4. `claims_que_nao_podem_ser_feitos` é obrigatório e não pode estar vazio: toda obra tem limite.
5. Escreva para leitor não especialista — explique sigla e termo técnico na primeira aparição — sem
   perder precisão, valor, divergência ou ressalva.
6. `pertinencia.escopo`: se a obra é ATER (extensão rural) ou outro tema, diga isso; não force
   enquadramento habitacional.
7. O JSON tem de ser válido: sem comentário, sem texto fora das chaves.

## Entrega

Grave em `fichas/<slug>.json`. Responda com: número de achados quantitativos, número de achados
qualitativos, e quantas partes você leu.
