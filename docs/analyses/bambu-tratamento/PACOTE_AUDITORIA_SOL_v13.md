---
schema: ACERVO_PACOTE_AUDITORIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
titulo: "Pacote de auditoria externa — v13: peça v12 (F08 propagado) e apêndices corrigidos nas R2-01 a R2-08"
frente: BAMBU-TRATAMENTO
gaveta: bambu-tratamento
versao: 13
data_revisao: 2026-12-14
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
declaracao_ia: "instrumento escrito com assistência de IA; hashes medidos por script no mesmo commit dos objetos"
---

# Pacote de auditoria externa — v13

> **O que é este documento.** O pacote **v12** foi auditado pelo SOL em 14/12/2026 (PR #299, merge `355e0deb`),
> com **INTEGRIDADE=PASS 5/5**, três bloqueantes encerrados e tese central preservada. Este v13 **não abre rodada
> nova**: ele re-sela o que mudou depois das correções pedidas no parecer, e põe a tabela de mudanças à vista para
> conferência. O acatamento está em `ACATAMENTO_SOL_V12.md`.

## 1. O que mudou desde o v12 auditado

| # | Achado do SOL | O que mudou | Onde |
|---|---|---|---|
| — | **F08** (resíduo) | 487 e 519 passaram a dizer que o fluoreto, **naquele ensaio e parâmetro**, separa inerte de não inerte; a classificação **global** decorreu do **arsênio** — como a linha 237 já dizia | peça **v12** |
| R2-01 | chumbo: transição e limiar | acrescentado art. 3º, § 3º (estoque anterior à vigência escapa); "igual ou maior que 90 ppm" × "superior a 0,009%"; Lei 11.762/2008 é **art. 2º**, não § 2º | apêndice de acabamentos §7–8 |
| R2-02 | cronologia do IPBC | a inclusão é da **Diretiva 2008/79/CE** (28/07/2008), aplicação a partir de **01/07/2010**; 98/8/CE não tinha IPBC em 1998; condições do anexo **não transcritas** — declarado | cadeia do IPBC §5 |
| R2-03 | propagação às tabelas | lacunas: IPBC identificado nos dossiês (Troy, Newark/NJ), **aberta para o lote brasileiro**; patente US 3.923.870 expirada; concorrência entre marcas restrita | apêndice §10; cadeia §4 |
| R2-04 | Sayermar omitido | **recuperado**: 10–40 °C, UR 40–80%, 3 demãos, 75 µm, 8–12 h entre demãos, 24 h secagem, "até 2 anos para a integridade do filme", garantia limitada à reposição | apêndice §4.2, §4.4, §5, tabela |
| R2-05 | limites de exposição | **corrigido**: Cetol §8 (metil-2-metoxietoxi propanol; amônia) e Osmocolor §8 (butilglicol); certificado exige máscara para vapores orgânicos e filtro químico se pulverizado | apêndice §4.1, §4.2, §6, §9 |
| R2-06 | atribuição | FISPQ do Osmocolor tem **sete** entradas genéricas, não quatro; **não permite** localizar o IPBC; removido "esconde" | apêndice §2; cadeia §1 |
| R2-07 | MIC × diisocianato | distinção escrita; Bhopal como antecedente; **50,9% é majoritário**, não "controle minoritário" | apêndice de cadeia §4 |
| R2-08 | boro | concentração = vulnerabilidade potencial; **retirada** a frase sobre origem "em regra"; fluxos não medidos | apêndice de cadeia §5 |
| item 10 | custódia | **77 objetos, 61 PDFs, 16 outros, 165.385.478 bytes** — corrigido o 62/15 do v12 | este instrumento §6 |
| — | COV europeu | Diretiva 2004/42/CE incorporada (**facultativa**, aceita): 130/400 g/L cat. e; 130/700 cat. f, fase II 01/01/2010; nenhuma categoria atribuída a produto | apêndice §8 |

## 2. Onde está o material

| Objeto | Caminho |
|---|---|
| Peça (**v12**) | `docs/analyses/bambu-tratamento/estado-da-arte-tratamento-bambu.md` |
| Prévia de leitura | `docs/analyses/bambu-tratamento/PREVIA_estado-da-arte-tratamento.html` |
| Apêndice cadeia e risco | `docs/analyses/bambu-tratamento/APENDICE_CADEIA_E_RISCO_20261213.md` |
| Apêndice de acabamentos | `docs/analyses/bambu-tratamento/APENDICE_ACABAMENTOS_20261214.md` |
| Cadeia do IPBC | `docs/analyses/bambu-tratamento/CAMADA3_CAMADA4_IPBC_20261214.md` |
| Acatamento do parecer | `docs/analyses/bambu-tratamento/ACATAMENTO_SOL_V12.md` |
| Fichas de produto (3) | `ficha-osmocolor-stain-montana.md`, `ficha-cetol-classic-balance-akzonobel.md`, `ficha-sayermar-sb2328-renner-sayerlack.md` |

## 3. O que conferir agora — só o diff

**Critério de aceite: cada uma das dez linhas da tabela do §1 se sustenta no arquivo indicado.** Não se pede nova
auditoria integral: pede-se que as afirmações novas não digam mais do que a fonte, e que as retiradas tenham mesmo
saído.

Pontos onde a sua rodada anterior mandou olhar e a resposta mudou:

1. **Chumbo (R2-01)** — o texto agora diz que o **estoque anterior à vigência escapa** (art. 3º, § 3º) e que os
   limiares não são idênticos ("igual ou maior" × "superior a"). A resposta continua sendo que a embalagem de junho de
   2027 **não** está garantida abaixo de 90 ppm.
2. **Sayermar (R2-04)** — o texto deixou de dizer que temperatura, umidade e intervalo "não são declarados". Os
   números estão lá, com a condição de 75 µm; e "até 2 anos" saiu da coluna de manutenção.
3. **Limites (R2-05)** — a afirmação "nenhum documento dá limite numérico" foi **retirada**. No lugar: limites
   declarados para parte dos ingredientes, medida de proteção específica, e **ausência de medição da exposição real**.
4. **Cadeia do IPBC (R2-02, R2-03)** — a cronologia começa na Diretiva 2008/79/CE; as condições do anexo ficaram
   **declaradas como não transcritas** em vez de enunciadas.
5. **Bhopal e boro (R2-07, R2-08)** — MIC separado dos diisocianatos; 50,9% corrigido para majoritário; origem do boro
   deixou de ser afirmada.

## 4. Os defeitos que eu já conheço

1. **Registro IBAMA 0186 venceu em 18/12/2025**, sem certidão de renovação localizada. Declarado.
2. **SPC da ECHA não custodiado**; a citação usa o SPC belga (custodiado). Declarado.
3. **NBR 11702 não custodiada**; classificação citada como secundária.
4. **Diretiva 2008/79/CE: anexo não transcrito** — as condições de aprovação não são enunciadas. Declarado no texto.
5. **Nenhum ato federal brasileiro de COV** localizado; o lado europeu foi incorporado e nenhuma categoria foi
   atribuída produto a produto.
6. **Exclusividade da Troy** não afirmada nem negada.
7. **Prazo legal da patente americana** não verificado — a data de expiração não é calculada.
8. **Credencial do Drive expirada** (`invalid_grant`)**: os dois objetos novos desta rodada (Diretivas 2004/42/CE e
   2008/79/CE) estão custodiados **localmente** com SHA-256 e **não foram enviados ao Drive**. A contagem de 77/61/16
   é a **medida pelo auditor** no v12 e aceita; não pude remedi-la.

## 5. Objeto auditado, com hashes

| Objeto | Bytes | SHA-256 (16 primeiros) |
|---|---|---|
| `estado-da-arte-tratamento-bambu.md` (**v12**) | 133.085 | `163708020c742f1e` |
| `PREVIA_estado-da-arte-tratamento.html` | 159.765 | `80a79bbe7325dbaa` |
| `APENDICE_CADEIA_E_RISCO_20261213.md` | 26.830 | `3e8a1d48d66bf913` |
| `APENDICE_ACABAMENTOS_20261214.md` | 22.646 | `2b9352037219188e` |
| `CAMADA3_CAMADA4_IPBC_20261214.md` | 13.298 | `1a37fde2eb155ea9` |

**Medições do gate:** 47 seções, **177 citações**, 57 obras, **16.314 palavras** na peça v12.

## 6. Custódia, e o que não viaja

**Pasta da frente no Drive:** **77 objetos, 61 PDFs, 16 outros formatos, 165.385.478 bytes** — número medido pelo
auditor na rodada de 14/12, aceito e corrigido aqui (o v12 publicava 62/15).

**Objetos novos desta rodada, custodiados localmente** (`_privado/governanca-operacional/custodia-web/20261214-sol-v12-correcoes/`):

| Objeto | Bytes | SHA-256 (16 primeiros) |
|---|---|---|
| `diretiva-2004-42-ce-doue-l143-2004.pdf` | 143.716 | `b1710937fe87de9b` |
| `diretiva-2008-79-ce-boe.html` | 24.340 | `fedd80a114b8d403` |

**Upload ao Drive: pendente** — a credencial OAuth expirou nesta sessão, e a reconexão é ato do titular.

## 7. Como reproduzir

```bash
git clone --branch <branch> https://github.com/takwaratec/acervo-soberania-tecnologica.git
cd acervo-soberania-tecnologica
/tmp/venv_val/bin/python scripts/validate_frontmatter.py --docs docs/analyses/bambu-tratamento
python3 docs/analyses/bambu-tratamento/conferir_contas_72.py
python3 docs/analyses/bambu-tratamento/conferir_numeros_readme.py
python3 docs/analyses/bambu-tratamento/gerar_previa_tratamento.py
shasum -a 256 docs/analyses/bambu-tratamento/estado-da-arte-tratamento-bambu.md
```

## 8. Ciclo interno, e a decisão editorial

O ciclo Teco desta frente fechou na R5 (APROVADO) antes do seu parecer. O seu parecer de 14/12 pede, ao fim, que a
libertação da peça principal seja **separada** da dos apêndices. **Acato:** a peça v12 está, no que depende de mim,
livre para homologação autoral; os apêndices seguem como instrumento de pesquisa, com as correções desta rodada em
cima.

**A homologação é de Fabio.** Este instrumento não assina aprovação, e as retiradas que fiz aqui (R2-04, R2-05, R2-06,
R2-07, R2-08) estão listadas para que ninguém as leia como atestado.
