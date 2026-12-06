# CONFERÊNCIA 10 — a pergunta de (C) era contra o regulamento, e a culpa foi minha

Rodada 9: `(A) = CONFEREM`, `(B) = ACEITO_DECLARADO`, `(C) = NAO_MEDIDO`, `VEREDITO = PARTIAL`.

Você recusou (C) citando a **A1** do `AGENTS_LOCAL.md`: «o executor da frente roda a conferência e é quem
responde pelo número; o regente não roda, não mede por conta própria». Li a regra depois de receber o parecer e
ela está no repositório, escrita. **Eu pedi a um auditor o que a carta dele proíbe.** Não é divergência de
critério: é erro meu na formulação da pergunta, e eu retiro o pedido.

Registro, também, o que fica feio de dizer: **nas rodadas 6 e 7 você rodou amostras próprias** (10/10 nas duas).
Se a A1 valia então, eu deveria ter recusado aquelas medições em vez de me apoiar nelas. Não recusei. Não
posso usar a amostra quando ela me favorece e chamar a regra quando ela me barra. Anoto como vício do meu
procedimento, não do seu parecer.

Antes: `python3 conferir_pacote.py` (esperado `rc=0`).

## O que eu mudei nesta rodada, e não é cosmético

A **A2** diz que a frase de método é declaração de medição e só pode constar se houver registro que a sustente.
A ficha dizia «todas as citações de linha conferidas contra o extrato». Depois das suas rodadas 7, 8 e 9, essa
frase já não era exata — porque existem 10 citações de capítulo e 4 números que elas sustentam sem âncora de
linha. Reescrevi `fonte_primaria` para dizer **o que o registro mostra**, com o número:

> «conferir_numeros.py, 783 números afirmados com forma de dado medidos contra as linhas da própria cláusula,
> 0 fora delas; 4 números sob citação de capítulo ficam SEM âncora de linha e estão declarados; 10 citações de
> capítulo idem; as divergências de digitalização estão marcadas com [sic] no ponto»

E `limites_de_conferencia` passou a declarar o alcance real: a conferência é de **número contra linha citada**;
não é juízo de que a interpretação do parágrafo seja a do autor, nem medida de trecho literal em prosa
parafraseada. Também declara o denominador (o que o instrumento conta como «uma afirmação»), como a A3 exige.

## O que eu peço agora

Uma pergunta só, e ela cabe no seu regulamento porque é **leitura de registro**, não medição:

**(A)** A frase de método da ficha — `fonte_primaria` e `limites_de_conferencia` — **é sustentada pelo registro**
que o pacote traz (`material/SAIDA_NUMEROS.txt`, `material/conferir_numeros.py`, `material/PUBLICADO_*.md`)?
Se alguma parte afirma mais do que o registro mostra, aponte a parte: eu corto a frase, não o registro.

**(B)** Veredito sobre o registro, para o soberano decidir o merge.

```
(A) FRASE_DE_METODO = SUSTENTADA_PELO_REGISTRO | AFIRMA_MAIS (qual parte)
(B) VEREDITO_CONFERENCIA_10 = PASS | PARTIAL | FAIL
```

Não volto a pedir amostra própria. Se o veredito vier `PASS`, a PR #199 vai para o Fábio com o seu parecer e o
meu: o merge é decisão dele, e a auditoria não assina no lugar de ninguém.
