# CONFERÊNCIA 2 — só o que ficou aberto

Rodada anterior: `FURO_1..10`. Resultado: 6 `RESOLVIDO`, 3 `PARCIAL`, 1 `NAO_RESOLVIDO` (`FURO_8`,
fail-open). **As três parciais e o não-resolvido tinham a mesma causa, e ela é minha: empacotamento.**

Eu endureci o portão no repositório e **copiei para `material/` a versão anterior**, já empacotada. Você
auditou a cópia certa de um arquivo errado, e o achado era procedente. O mesmo vale para o `ESCOPO_DA_PR.md`,
que eu citei e não coloquei no pacote, e para o `BRIEF.md`, que continua afirmando «superconjunto».

Antes de qualquer coisa, rode:

```
python3 conferir_pacote.py
```

Ele falha quando uma cópia diverge do original, quando um objeto publicado diverge, e quando o instrumento
não implementa a conferência de linha. `rc=0` significa que o que está em `material/` **é** o que está no
repositório publicado. Eu rodei: `PACOTE CONFERE — 9 copias identicas, 3 objetos publicados conferidos`.

Não reabra o resto. Só estes quatro:

---

## FURO_2 — Rousseau: a frase do BRIEF · era `PARCIAL`

**Corrigido por emenda, não por reescrita.** `EMENDA_BRIEF.md` retifica a frase «a de 04/12 é superconjunto» e
dá a redação correta: mesmo conjunto de 792 números distintos, com uma âncora trocada — `l.236` → `l.290` — e a
troca é a favor de 04/12, porque l.290 diz «le Souverain n'est jamais en droit de charger un sujet plus qu'un
autre».

O `BRIEF.md` auditado **não foi alterado** — o sha256 dele continua o mesmo da primeira rodada, de propósito.
Se preferir, registre que a frase original segue falsa no documento histórico e verdadeira apenas na emenda; eu
prefiro assim a apagar o objeto auditado.

O extrato do Rousseau continua fora do pacote. `NAO_VERIFICAVEL` segue sendo resposta legítima para a troca.

## FURO_5 — a medida declarada × o código entregue · era `PARCIAL`

Causa: cópia velha. Agora `material/portao_custodia_e_citacao.py` é o arquivo do repositório, com sha idêntico
(`conferir_pacote.py` verifica isso e o próprio verificador procura as três marcas — `arquivo_extracao`,
`linhas_nao_custodiadas`, `CIT_L` — e falha se não estiverem).

Confira a resposta que você mesmo deu, agora contra o instrumento certo:
`SAIDA_N1_CANONICA.txt` traz a linha `linhas de extrato medidas: 3 ficha(s) · N ciacoes de linha · M trechos
literais conferidos contra o extrato`. Se essa linha não existir na saída, o instrumento é o errado e o achado
volta a ser seu.

## FURO_7 — nota de amostra no Rousseau · era `PARCIAL`

Você apontou: `ancoras_verificadas: 3` sem dizer que é amostra. **Estava certo** e eu tinha dito que a nota
existia. Agora existe: `material/PUBLICADO_rousseau-1762-contrato-social.md` traz `nota_de_ancora` declarando
que as 3 são amostra de 935 citações de linha em 792 números distintos, e que o campo não afirma cobertura total.

## FURO_8 — fail-open · era `NAO_RESOLVIDO`

O furo que você nomeou. Duas perguntas, e a segunda é a que importa:

**(a) O instrumento agora mede o que diz medir?** `material/portao_custodia_e_citacao.py` — leia o bloco
marcado «6. LINHA_DE_EXTRATO». Ele carrega `arquivo_extracao` do front matter da ficha, confere existência de
cada linha citada, e trata linha fora do extrato como **falha**.

**(b) `linhas_nao_custodiadas` virou atalho?** Este é o meu medo e o seu achado. O que eu fiz para limitar:

- só é honrado em regime **`custodia-parcial`** — em `linha-de-extrato` declarar não adianta nada;
- a declaração **não** silencia o resto: as linhas declaradas saem da contagem de falha e o campo aparece na
  saída (`declaradas fora da custodia: N`), então o número fica visível em vez de sumir;
- **N3 é o controle**: a ficha canônica com a declaração removida devolve `rc=1` com 1.150 linhas fora. Ou
  seja, a declaração é o que separa falha de silêncio — e silêncio, sem ela, não passa.

Onde ele **continua** podendo ser atalho, e eu declaro: um agente mal-intencionado pode declarar
`linhas_nao_custodiadas: "1-99999"` e o gate aceita, porque o gate verifica a aritmética, não a honestidade da
faixa. O que impede isso não é o instrumento — é o `†` no corpo, o rebaixamento de regime e o fato de a faixa
estar escrita na ficha, onde qualquer leitor confere. Se você achar que isso não basta, diga qual seria o
critério mínimo verificável, porque eu não sei um que não dependa de boa-fé.

**Controles atualizados, todos com o instrumento atual:** N1 `rc=0` PASS · N2 `rc=1` 809 linhas fora · N3
`rc=1` 1.150 linhas fora.

## FURO_10 — `ESCOPO_DA_PR.md` fora do pacote · era `PARCIAL`

Agora está em `material/ESCOPO_DA_PR.md`, e o verificador confere que é idêntico ao do repositório. A dívida
declarada nele (121 de 158 `.md` sem campo `frente:`) não mudou — ela é o conteúdo do achado, não um defeito de
empacotamento.

---

## Resposta

```
FURO_2  = RESOLVIDO | PARCIAL | NAO_RESOLVIDO
FURO_5  = ...
FURO_7  = ...
FURO_8  = ...
VEREDITO_CONFERENCIA_2 = PASS | PARTIAL | FAIL
ACHADOS_NOVOS = <n>   (só o que nasceu desta rodada)
```

Se o `linhas_nao_custodiadas` continuar fail-open aos seus olhos, diga na primeira linha. Esta é a última
rodada que eu peço: se fechar, eu entrego como está, com o que ficou declarado.
