---
schema: ACERVO_PACOTE_AUDITORIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Pacote de auditoria externa — v7: o quadro legal do bambu, a contagem do Ibama e o que sobrou da v6"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
responsavel_curadoria: Fabio F. Resck
auditor_convidado: "Sol (auditoria externa)"
versao_pacote: 7
data: 2026-12-11
---

# Pacote de auditoria externa — v7

## 1. O que mudou desde a v6, em uma página

A v6 recebeu parecer `NAO APTO — correções materiais localizadas`, com oito achados. Os oito foram acatados e corrigidos. **E a correção do oitavo abriu uma pergunta que o parecer não fazia**, e que virou a mudança maior desta versão: se existe norma de tratamento de bambu, que mais existe no Brasil sobre bambu, e por que o texto tratava o país como se não houvesse arcabouço?

A busca que se seguiu encontrou **três camadas legais, cada uma parada num ponto diferente** — e essa é a seção 5.4, inteiramente nova:

- **A lei existe e não foi regulamentada.** A Lei 12.484/2011 institui a Política Nacional do Bambu, e o art. 4º, III, cria **certificação de origem e de qualidade** — o instrumento que converteria "bambu tratado" em categoria verificável. Catorze anos sem decreto. A Comissão de Agricultura da Câmara fez audiência pública sobre isso em 16/12/2025.
- **A norma técnica existe e não tem verificação.** A NBR 17043:2023 pertence à família do CB-002, com a NBR 16828-1:2020 (projeto, objeto declarado inclui durabilidade, 31 p.) e a NBR 16828-2:2020 (ensaios, 17 p.).
- **O registro do preservante existe e é concentrado.** Lista do Ibama de 21/08/2024: 42 produtos, **16 ativos distintos**, CCA e tribromofenol com 8 cada, cipermetrina 9, creosoto **1**, boro **2**.

E um achado jurídico que o corpus técnico não tinha: **a disputa interpretativa sobre o bambu como espécie invasora**, que o setor liga ao não reconhecimento de crédito de carbono para floresta de bambu, relatada na audiência e não resolvida por ato consultado.

**A tese que a v7 sustenta, e é mais fraca e mais difícil de contestar que a da v6:** o Brasil tem norma, tem lei e tem registro, e **as fontes consultadas não demonstram articulação entre os três**.

## 2. As quatro perguntas desta rodada

Não são critério de aceite; são onde a auditoria rende mais.

1. **As duas normas que a v6 pediu estão agora corretamente delimitadas?** A NBR 17043, a NBR 16828-1/-2 e a NBR 10004-1/-2 foram confirmadas em catálogo (status, edição, páginas, objeto) e **nenhuma foi lida em texto integral**. Existe alguma passagem que atribua a elas requisito, prazo, retenção ou método que o catálogo não demonstra? A auditoria interna achou uma ("a norma pressupõe preservante registrado") e ela foi retirada; vale procurar outra.
2. **A tabela do Ibama fecha?** 16 ativos, 54 ocorrências em 42 produtos, critério declarado antes do número. Recontar é bem-vindo — **a contagem errou duas vezes antes de fechar**, e o histórico das três versões está registrado na ficha.
3. **A distinção entre "não há" e "não se achou" está cumprida em todo o documento?** Este foi o defeito mais persistente do ciclo: a mesma afirmação de ausência sobreviveu em quatro rodadas, sempre com redação nova, e uma vez na *conclusão* que herdava a premissa já corrigida.
4. **A divergência entre duas fontes oficiais está tratada com honestidade?** As notas taquigráficas registram **42 projetos e R$ 304 milhões** nos editais do MCTI; a reportagem da Agência Câmara registra **cerca de R$ 44 milhões**. O texto registra as duas, declara que não batem, e não usa nenhuma como base de argumento.

## 3. Objeto auditado, com hashes

Commit de conteúdo: `5ba8c15c` (branch `sol-r1`), mergeado na main em `fde56ffd`.

| Objeto | Bytes | SHA-256 |
|---|---|---|
| `estado-da-arte-tratamento-bambu.md` | 109.564 | `0acb9533 5d856277 12c5a3b7 3c824307 9d2a9485 05b83695 7fc3e2f9 fc7e5f15` |
| `PREVIA_estado-da-arte-tratamento.html` | 133.185 | `905f044a e36b721f 6c77f1f5 bf80c937 c37ff6d1 8adfcd8a 9a0ad754 f4d812ec` |

Medições do gate, no commit: **39 seções, 169 citações, 53 obras referenciadas, 13.383 palavras** (critério: tokens alfabéticos de 2+ letras, exclui código e citações curtas).

**A prévia é reprodutível:** `python3 gerar_previa_tratamento.py` sobre o markdown da main produz o HTML com o hash acima, byte a byte. Verificado nesta rodada.

## 4. Como reproduzir

```bash
python3 docs/analyses/bambu-tratamento/gerar_previa_tratamento.py            # 14 verificações verdes
python3 docs/analyses/bambu-tratamento/gerar_previa_tratamento.py --self-test # mutações dirigidas
python3 docs/analyses/bambu-tratamento/conferir_contas_72.py                  # 6 contas da seção 7.2
python3 docs/analyses/bambu-tratamento/conferir_numeros_readme.py             # contagens do índice
python3 scripts/validate_frontmatter.py --docs docs/analyses/bambu-tratamento
```

Saída esperada: `TODOS OS CHECKS VERDES`; `AUTO-TESTE: todo defeito caiu no check que devia acusá-lo`; `CONSISTÊNCIA ARITMÉTICA OK (verificação parcial, não gate de verdade)`; `TODOS OS NÚMEROS CONFEREM`; `0 erros, 0 avisos`.

## 5. Mapa do documento

- **Parte 1** — por que o tema importa; a tese; o que as obras mostram.
- **Parte 2** — o que o tratamento mede: penetração × retenção, lixiviação, ensaios biológicos, indústria.
- **Parte 3** — classificação de resíduo, com a nota de vigência da NBR 10004-1/-2:2024 e a transição CETESB.
- **Parte 4** — limites de comparação (água de consumo × lançamento × lixiviado); o que fica fora da agenda.
- **Parte 5** — síntese por elemento; **5.4 é nova**: o quadro legal em três camadas.
- **Parte 6** — o que se pode e não se pode afirmar; as oito lacunas nomeadas.
- **Parte 7** — glossário para leitor não especialista; as contas da seção 7.2; as normas que aparecem no documento.
- **Bibliografia** — 53 entradas: 43 acadêmicas e técnicas, 10 legais, normativas e administrativas.

## 6. Custódia — os 12 objetos da rodada F

Em `_privado/fontes-documentais/rodada_f_normas_bambu/`, com `MANIFESTO.json` e sha256 por objeto. Nenhum viaja no repositório público.

| Objeto | Bytes | SHA-256 (início) |
|---|---|---|
| `IS_9096_2006_preservation_bamboo.pdf` | 1.071.378 | `f661839bac75c892…` |
| `Lei_12484_2011_politica_bambu.htm` | 9.281 | `180c35b9452a7c97…` |
| `bn_nbr-10004-1-…html` | 164.452 | `87d9799a71fc2172…` |
| `bn_nbr-10004-2-…html` | 156.573 | `fdb40e5f535d27a8…` |
| `buscanormas_NBR16828-1.html` | 144.451 | `4c58ac96581c7d43…` |
| `buscanormas_NBR16828-2.html` | 142.455 | `76b516ad5ebf7800…` |
| `buscanormas_NBR17043.html` | 138.363 | `0fa737d984326116…` |
| `camara_1232498_debate_regulamentacao.html` | 59.869 | `464e778b8ae7c4e9…` |
| `camara_1234751_cobra_regulamentacao.html` | 64.909 | `48035af4ab0ab176…` |
| `camara_escriba_audiencia_20251216.pdf` | 448.332 | `ec74caf3f29886a0…` |
| `ibama_legislacao_preservativos.html` | 292.667 | `1d499a8770c04773…` |
| `ibama_preservativos_registrados_20240821.xlsx` | 20.568 | `52eb4c955f751384…` |

**Os três que interessam para esta rodada** e que se pode abrir sem comprar nada: a planilha do Ibama (é dela que sai a contagem), as notas taquigráficas de 16/12/2025 (é delas que saem as falas e as páginas) e a reportagem oficial (é dela que sai o R$ 44 milhões).

## 7. O que a peça declara não saber

- Retenção, prazo, método ou requisito exigido pela NBR 17043, pela NBR 16828-1/-2 e pela NBR 10004-1/-2: **texto integral não lido**.
- Transição da CETESB: a DD 078/2025/I/C **não está custodiada** — o sítio responde 403 a acesso automatizado; existência e efeito vêm de fonte secundária, e isso está escrito no texto e na ficha.
- CONAMA 237: **não custodiada**; a transcrição da audiência grafa "nº 237, de 2017" e a resolução é de 1997; o texto corrige a data e **não atribui ao ato nenhum conteúdo além do que a fala lhe atribui**.
- Aplicação de preservante registrado para madeira **em bambu**: não verificada; é a lacuna 4 da seção 6.3.
- Formulação de tanino da lista do Ibama × formulação medida na tese de Gauss: não conferidas.
- Vida útil por situação de uso: nenhuma obra converte classe de ensaio em anos.

## 8. O que o gate não mede

Quinze pontos, e os principais: não mede se o número citado no corpo é o número da ficha; não mede aritmética fora da seção 7.2; não distingue afirmação sobre o corpus de afirmação sobre o mundo; não mede coerência entre resumo, conclusão e agenda — foi ali que os quatro sobreviventes do ciclo se esconderam.

**O instrumento de contas declara o próprio limite no cabeçalho:** lê premissas do texto, não audita a fonte, e cobre só a 7.2.

## 9. O ciclo interno, declarado

Sete rodadas de revisão adversarial interna sobre esta frente. **Nenhuma encontrou erro de conteúdo novo depois da R7; todas encontraram a correção anterior incompleta.** O defeito real deste ciclo foi propagação, e as três formas ficaram nomeadas em `ACATAMENTO_TECO_R11_R12.md`: sobrevivente literal, sobrevivente por herança (a conclusão herda a premissa já limitada) e sobrevivente por critério (o número fecha por construção).

A R12 devolveu `VERDICT=APTO, PONTOS_ABERTOS=0`, com 18 ocorrências do padrão varridas e 18 legítimas. **Esse parecer interno não homologa o conteúdo** — libera o pacote para esta rodada.

## 10. Onde atacar primeiro

Se o tempo for curto, nesta ordem:

1. **A seção 5.4 inteira** — é conteúdo novo, escrito em uma rodada, e é onde uma inferência normativa já foi retirada por auditoria interna. Toda ela depende de catálogo, não de texto integral.
2. **A tabela da 5.4.3** — recontar a planilha. Duas versões anteriores estavam erradas.
3. **O parágrafo do arsênio na 7.2** — foi o achado bloqueante da v6, e a redação final separa volume final de água acrescentada.
4. **A conclusão 6.1 e a agenda 6.3** — os lugares onde a versão antiga sobreviveu mais vezes.

## 11. Fronteira

A peça é estado da arte com **tese autoral assumida**, dirigida a leitor instruído não especialista. **Não é** minuta de decreto, parecer jurídico, revisão sistemática com protocolo, nem pedido de homologação. A análise normativa aprofundada — minuta, rito, competências, prazos — é outro artefato, e a voz autoral é rodada própria.

## 12. Regra do hash divergente, mantida

Se o hash de qualquer objeto não bater com a tabela da seção 3, **nomeie a divergência antes de emitir parecer**: parecer sobre outro objeto não vale, e nesta frente isso já aconteceu uma vez.
