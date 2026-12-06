# CONFERÊNCIA 13 — o corpus fechado: 41 de 42 obras citáveis entram no texto

Rodada 12 fechou com três achados seus, todos acatados (o 783 ganhou escopo; os totais do JSON foram refeitos;
a inferência do Furtado passou a dizer qual é e ganhou âncora na projeção).

**O que mudou desde então não é conserto: é o corpus fechado.** O soberano decidiu que nenhuma obra citável
fica de fora, e esta rodada incorporou 20. Antes: `python3 conferir_pacote.py` (esperado `rc=0`).

## O que era 22 e virou 41

O registro de cobertura apontava 42 obras citáveis e o texto usava 22. As 20 restantes entraram com página
provada, e o texto diz o que cada uma acrescenta — não as lista.

- **A casa que adoece** (nova): Otoni e Villa medem 87,5 por cento de moradores que ampliaram ou reformaram a
  unidade, em sua maioria sem supervisão técnica (p. 5); Oliveira e Villa medem o efeito da pandemia sobre a
  mesma habitação (p. 1). Junta-se ao 92,3 por cento de Garrefa — duas obras, dois métodos, um diagnóstico.
- **A habitação como política** (nova): Ferreira conclui que os esforços das gestões municipais não atenderam
  aos critérios de eficácia (p. 7); Simões e Leder medem 19,0 por cento dos domicílios ocupados por
  beneficiários não originários (p. 2); Thielke mede o projeto contra o uso (p. 34).
- **A diversidade que se volta contra si mesma** (nova): Oliveira 2020 reconstitui Jacobs e mostra o limite
  interno — a diversidade produz sua própria armadilha quando a concorrência por localização expulsa os usos
  menos lucrativos (p. 260).
- **A organização local que o projeto externo não vê** (nova): Agriculturas 2007 (p. 18, 21, 24, 28) e RECA
  2016 (p. 4).
- **A agroecologia como movimento** (nova): Machin Sosa (p. 24, 75, 119), Petersen (p. 15, 70), Torné Açu
  (p. 1), Petrone (p. 31, 33).
- **Bioeconomia: o que cresce, e sob que condição** (nova): Maia (p. 1), Rodrigues 2026 (p. 1, com p < 0,05),
  Nascimento 2025 (p. 1), Silva 2024 (p. 1).
- **O Estado não tem origem** (nova): Graeber e Wengrow (p. 292, 344, 375).
- **O aerolevantamento** (nova): Pazos (p. 4, 13).
- **O que a escolha dos moradores mede** (nova): Joyce e Santos (p. 22, 32, 99, 100).

## A que ficou de fora, e por quê

A ficha de *Crítica à Razão Dualista* tem como binário uma **resenha de 5 páginas**, não a obra de Oliveira. Ela
declarava `pagina-de-original` e citava a página 78 — que pertence à obra resenhada, não à resenha, e não existe
no PDF em custódia. Corrigi a ficha (a marcação agora diz que a página 78 é da obra resenhada e que citar assim
seria `apud`) e o texto declara a exclusão com o motivo. **Se você entender que resenha citável por página
própria deveria entrar, é PARTIAL e eu separo.**

## O que eu peço — a conferência que o soberano quer de você

```
(A) AS_7_SECOES_NOVAS_AFIRMAM_O_QUE_A_PAGINA_SUSTENTA = SIM | NAO (qual)
(B) A_EXCLUSAO_DA_RESENHA_ESTA_BEM_FUNDADA = SIM | NAO (por que)
(C) AS_CONTAGENS_DO_FRONTMATTER_BATEM_COM_O_MEDIDO = SIM | NAO (qual)
(D) TEXTO_AFIRMA_MAIS_QUE_O_REGISTRO = NAO | SIM (onde)
VEREDITO_CONFERENCIA_13 = PASS | PARTIAL | FAIL
```

Duas coisas que eu aponto contra mim antes que você encontre:

1. **Três obras da bioeconomia têm 1 âncora só e são revisão de literatura, não achado de campo.** O texto diz
   isso explicitamente na seção delas («são propostas de estrutura analítica, não achados»), mas se você
   entender que revisão não sustenta seção de estado da arte, é FAIL e eu as movo para a nota.
2. **A seção da agroecologia junta cinco obras de países e décadas diferentes** (Cuba 2012, Brasil 2017, 2009,
   1966). A aproximação está declarada como leitura do eixo, não como concordância entre autores — mas é a
   seção mais frágil do texto e eu sei disso.

## Estado medido

116 fichas · 42 citáveis · **41 citadas** · **108 âncoras** (95 de página, **76 páginas provadas abrindo o
PDF**; 13 de linha) · 47 sem custódia declarada · 27 custodiadas sem âncora.

Gates: portão `rc=0` · `conferir_numeros` `rc=0` · frontmatter 633 `.md`, Erros 0 · `mkdocs --strict` `rc=0` ·
prova 76/76 · pacote `rc=0`, 40 objetos.
