---
schema: ACERVO_ACATAMENTO
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Acatamento do parecer externo Sol R2: o fluoreto que eu chamei de perigoso, a lista que eu chamei de mercado, e os treze-versus-dezessete"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
responsavel_curadoria: Fabio F. Resck
auditor: "Sol (auditoria externa, R2 sobre o pacote v7)"
objeto_auditado: "pacote v7 — commit e2e3e211"
veredito_do_auditor: "FAVORAVEL_A_EDICAO_AUTORAL_COM_CORRECOES_LOCALIZADAS — homologação não concedida"
achados: 4
data: 2026-12-11
---

# Acatamento do parecer Sol R2

## O que o parecer confirmou, conferido de forma independente

**Integridade: PASS.** O auditor recalculou os dois sha256 em quatro referências Git — `5ba8c15c`, `fde56ffd`, `e2e3e211` e a main — e os quatro conferem, com os tamanhos exatos (109.564 e 133.185 bytes).

**Contagem do Ibama: PASS.** Recontou as duas páginas do PDF oficial, conferiu visualmente, e chegou aos mesmos 42 produtos, 16 rótulos e 54 ocorrências. **Não pede nova contagem.**

E oito achados anteriores reavaliados: três resolvidos no essencial, dois parcialmente, três resolvidos. Não reabre nenhum.

## R2-01 — o fluoreto: eu troquei a norma de ensaio e a classe de resíduo

**Acatado, e é o achado mais grave da rodada.** Eu escrevi, na seção 7.2, que ultrapassar 1,5 mg/L "permite classificar o resíduo como perigoso". A fonte diz outra coisa, e ela mesma distingue os dois ensaios:

- **Solubilização (NBR 10006)**, referência **1,5 mg/L**: os 24 e 27 mg/L a ultrapassam, e o resíduo é **classe II A — não inerte**.
- **Lixiviação (NBR 10005)**, referência **150 mg/L**: o fluoreto ficou **abaixo**, e não classifica nada.
- **A periculosidade, naquele estudo, vem do arsênio** — não do fluoreto.

Eu peguei o número do ensaio de solubilização, apliquei a ele a consequência do ensaio de lixiviação e escrevi "perigoso". É o mesmo tipo de erro que o Sol já havia marcado no arsênio: trocar a régua e manter a conclusão. Corrigido em **três passagens** — seção 4.2, síntese por elemento e seção 7.2 —, e a analogia da piscina foi **retirada para esse parâmetro**, porque diluir extrato de solubilização em piscina compara duas coisas que não se comparam.

**Corrigi também a atribuição da fonte, que estava errada:** o estudo trata de madeira preservada com CCA **retratada com produto à base de boro e flúor** — não "CCA e CCB", como eu escrevia em dois lugares.

**A ficha já estava certa.** `ficha-ferrarini-2012-cca-boro-fluor.md` distinguia lixiviação de solubilização, dizia "classe II A — não inerte" e registrava que a periculosidade vem do arsênio. O erro foi meu, ao resumir a ficha para o texto e colapsar a distinção. Isso é um dado sobre o método: **a ficha detalhada não protege o texto que a resume.**

## R2-02 — a lista do Ibama: contagem certa, interpretação errada

**Acatado, e com um número novo que fecha a questão.** O auditor não pediu recontagem; pediu que eu parasse de chamar a lista de "radiografia do mercado legal brasileiro". Fui verificar as validades, que eu nunca tinha contado:

**Das 42 linhas, 22 têm validade anterior a 11/12/2026 e 20 seguem vigentes.** E mais: o creosoto aparece em **uma** linha, com validade **04/02/2026** — vencida; o tanino, em uma, com validade **04/09/2025** — vencida; o boro, em duas, **ambas vigentes até 2029**; o CCA, em oito, quatro vencidas e quatro vigentes.

Reescrito. O texto agora abre a seção dizendo o que a lista **não é** — registro administrativo histórico, não retrato do mercado ativo —, e afirma o que se pode afirmar: **em agosto de 2024 havia um registro de creosoto e um de tanino**, não "existe hoje um único produto" nem "o creosoto é mercado de nicho". A ficha ganhou a mesma ressalva e o campo de classe explicado: a coluna qualifica o **produto**, não cada ingrediente isoladamente.

## R2-03 — a faixa do Araujo: 13 a 18, não 17 a 18

**Acatado com a conta.** Recalculando sobre os valores que a própria peça imprime: 7,42×10⁻² ÷ 5,54×10⁻³ = **13,39**; 7,42×10⁻² ÷ 4,21×10⁻³ = **17,62**. "Entre dezessete e dezoito vezes" era falso para o ácido bórico. Corrigido nas duas passagens para **entre treze e dezoito vezes**, com as duas razões escritas.

## R2-04 — a audiência documenta dezembro de 2025, não hoje

**Acatado.** Eu estava usando a audiência de 16/12/2025 como prova do estado atual. Reescrito: **a política não estava regulamentada em dezembro de 2025**, que é o que as duas fontes oficiais documentam, e a peça **não localizou decreto posterior** — limite da busca, não prova de que não exista. A afirmação do setor sobre "nunca foi regulamentada" passou a ser registrada como o que o setor disse, não como verificação independente.

## Complementação documental

**CETESB 078/2025/I/C — recuperada e custodiada.** O endereço indicado pelo auditor funcionou: `cetesb_DD_078_2025.pdf`, 306.400 bytes, sha256 `210b84f8…`, 3 páginas. O texto integral confirma o que a peça dizia por fonte secundária: **NBR 10004:2004 até 31/12/2026**, **NBR 10004:2024 a partir de 1º/01/2027**, decisão de 17/11/2025. O limite "fonte secundária" sai da peça e da ficha.

**Portaria Ibama 151/1997 — não custodiada.** Os dois endereços do auditor falharam aqui: o SNIF responde **503** (sistema em manutenção) e o catálogo do Ibama responde **403** a acesso automatizado. Registrado como pendência com os endereços anotados, para nova tentativa.

**Nova resolução do CONAMA sobre lançamento de efluentes.** A peça ganhou **nota de vigência** na seção 7.3 e na referência [34]: o CONAMA aprovou em setembro de 2026 resolução destinada a substituir a 430/2011 (notícia do MMA de 11/09/2026, atualizada em 26/10/2026), **a publicação definitiva no DOU não foi confirmada**, e o texto continua aplicando a 430/2011 sem atribuir à nova nenhum requisito.

## O que o parecer deixa para a obra

O Sol não pede R13 interna e recomenda avançar para a **edição autoral**. Registro a parte que é minha e não dele: **o texto carrega o histórico das próprias correções** — "a versão anterior deste texto afirmava", "a revisão interna derrubou", "o auditor externo marcou". Isso é rastreabilidade de auditoria, e auditoria não é leitura. Na edição isso sai: o que fica é a afirmação correta e o limite da fonte, sem a narração de como se chegou nela. Os acatamentos preservam o histórico; a obra não precisa dele.

## Estado

`em-revisao-documental`, `homologacao_automatica: false`, `versao: 7` no front matter. Nenhuma ficha homologada. Homologação é do autor.
