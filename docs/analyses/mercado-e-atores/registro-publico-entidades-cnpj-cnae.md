---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
versao: 2
versao_anterior: "v1 (homologada documentalmente em 2026-12-29, PR #574, snapshot eae8dbbb)"
homologacao_automatica: false
titulo: "Registro público das entidades de bambu: CNPJ, CNAE e onde o estatuto está de fato"
data_revisao: 2026-12-29
responsavel_curadoria: Fabio Takwara
gaveta: mercado-e-atores
frente: MERCADO-E-ATORES
fonte_primaria: "Mapa das Organizações da Sociedade Civil (IPEA), API oficial de CNAE do IBGE, sites e estatutos das entidades"
proveniencia: "20 arquivos em externo/ com sha256 em REGISTRO_CUSTODIA.json; CNAE_subclasses_IBGE_API.json (3.648.251 B, 1.332 subclasses)"
---

# Registro público das entidades: onde o estatuto está, e o que o CNAE diz

**A pergunta do soberano era a certa:** *"essas entidades são de cunho público e deve haver uma fonte de registro desse estatuto que seja acessível."*
**Há — e não é o site de cada uma.** É o **Mapa das Organizações da Sociedade Civil do IPEA**, que publica, por CNPJ, a natureza jurídica, a data de fundação,
o endereço, o CNAE, o quadro de dirigentes e o **campo do estatuto**.

## 1. O CNAE do bambu: existe um, e só um

**A suspeita estava certa e a dimensão é menor do que parece.** Varri a **API oficial do IBGE** — **1.332 subclasses CNAE** — e o termo *bambu* aparece em
**quatro**. Só **uma** é de fabricação:

| CNAE | descrição | o que é |
|---|---|---|
| **1629-3/02** | **Fabricação de artefatos diversos de cortiça, bambu, palha, vime e outros materiais trançados, exceto móveis** | **o único CNAE de produção com bambu no nome** — está dentro da divisão 16 (madeira), grupo 162 |
| 4615-0/00 | Representantes comerciais de móveis e artigos de uso doméstico | bambu citado **na observação**, como item de comércio — não é código de bambu |
| 4649-4/99 | Comércio atacadista de outros artigos de uso pessoal e doméstico | bambu citado na observação |
| 4759-8/99 | Comércio varejista de outros artigos de uso pessoal e doméstico | bambu citado na observação |

**E há um CNAE que o soberano imaginava existir e não existe:** **02.20-9** é *extração de madeira em floresta plantada* — **não menciona bambu**. **Não há CNAE para
plantio de bambu, nem para estrutura de bambu, nem para muda de bambu.** Quem planta bambu se cadastra em madeira; quem constrói em bambu se cadastra em
construção civil. **Nenhum dos elos medidos aqui tem posição própria no código** (plantio, estrutura e muda), e o único código de produção com bambu no nome agrupa quatro materiais.

**Consequência medida:** contar CNPJ "de bambu" pela CNAE **conta bordado e cesto de vime junto** — a 1629-3/02 agrupa bambu, palha, vime e cortiça num código
só. **Não existe número oficial de empresas de bambu no Brasil, e essa é a razão técnica.**

## 2. As entidades, por registro público — o que o IPEA mostra

| entidade | CNPJ | natureza | fundação | CNAE registrado | estatuto no IPEA | quadro de dirigentes |
|---|---|---|---|---|---|---|
| **BambuSC** | **07.402.305/0001-79** | Associação Privada | **2005** | **defesa de direitos sociais** | **não informado** | **não informado** |
| **BambuBR** | **36.690.138/0001-07** | Associação Privada | **2018** | **pesquisa e desenvolvimento experimental** | **não informado** | **Juliana Cortez Barbosa**, presidente desde 07/12/2021 |
| **Ebiobambu** | **07.353.416/0001-32** | Associação Privada | **27/04/2005** (registro), fundada em **2002** | defesa de direitos sociais | não informado | **Celina Llerena** (presidente), Juan Clinton Llerena Junior, Roberto Hora Horris — desde 13/07/2010 |
| **AproBambu / ABRAFIBRAS** | **20.120.453/0001-69** | associação patronal | **27/11/2013** | **9411-1/00 — associações patronais** | não consultado | não consultado |
| **BAMCRUS** (Bambuzeria Cruzeiro do Sul) | **03.211.130/0001-61** | **OSCIP** | **1999** | não consultado | não informado | Lúcio Ventania (fundador) |
| **RBB** | **não localizado** | declara-se "organização acadêmica" | **2006** | — | — | diretoria nomeada no site |

**Três divergências medidas de uma vez:**

1. **O CNAE da BambuSC e o da BambuBR não são o mesmo**, e **nenhum dos dois é de bambu** — uma é *defesa de direitos*, a outra é *pesquisa*.
2. **O e-mail de contato registrado no IPEA para a BambuSC não é institucional** — o endereço está em domínio de empresa privada e fica fora desta peça,
   enquanto o site da associação publica `associacaobambusc@gmail.com`. **A entidade se cadastrou com endereço de terceiro, não com canal próprio.**
   Qual seja o vínculo entre esse endereço e a diretoria, a base pública não diz, e a peça não afirma.
3. **A RBB não aparece no Mapa das OSC.** Declara-se "organização acadêmica" — **e instituição acadêmica não é OSC para o IPEA**. Ou não tem CNPJ de
   associação, ou não se declarou. **Não consegui provar qual dos dois.**

## 3. O estatuto da BambuBR: está publicado, e é o mais completo dos quatro

**Onde:** `bambubr.com/estatuto` — **18.835 caracteres**, texto integral, não PDF.

| item | conteúdo |
|---|---|
| **Constituição** | associação civil de direito privado, sem fins lucrativos, **fundada em 20/04/2018**, duração indeterminada |
| **Base legal declarada** | **arts. 44 e 53 a 61 da Lei 10.406/2002** (Código Civil) |
| **Sede** | **Chácara Raízes, Rod. Comandante João Ribeiro de Barros (SP-294), km 588, Lucélia-SP** — **confirma o IPEA e desmente o Facebook** (que diz Adamantina) |
| **Pode criar unidades regionais** | **sim** (art. 4º) — e nenhuma aparece publicada |
| **Categorias de associado** | **três**: pessoa física, pessoa jurídica, benemérito |
| **Anuidade** | **PF R$ 120,00**; **PJ R$ 240,00** (dobro); **benemérito isento** |
| **Forma de admissão** | ler o estatuto → formulário de filiação + credenciamento → enviar a `adm@bambubr.com` **com RG e CPF ou CNH** → **avaliação do conselho administrativo** |
| **Assembleia ordinária** | **uma vez por ano, segunda quinzena de novembro**, com pauta fixa: programa do ano seguinte, relatório do ano em curso, **balanço patrimonial e prestação de contas** |
| **Quórum** | maioria simples em primeira convocação; **qualquer número em segunda** |
| **Voto eletrônico** | **previsto**, com registro nominal em ata |

**O achado está no artigo 14:** o estatuto exige a **aprovação** anual de balanço e prestação de contas em assembleia ordinária. **Não localizei, nas fontes consultadas desta gaveta** (site da entidade, estatuto e cadastro público), atas de aprovação ou demonstrativos publicados — o que registra lacuna de transparência pública nas fontes consultadas, mas não prova obrigação estatutária de publicação online nem descumprimento interno da norma.

**E a anuidade é dado econômico:** **R$ 120 por pessoa física** é o preço que a BambuBR cobra pela representação. É a única cifra de "preço de associação" que
esta gaveta tem.

## 4. Onde o estatuto NÃO está, e isso é achado de transparência

- **BambuSC**: estatuto em PDF de 8 páginas no próprio site, **e "não informado" no IPEA**. A entidade é mais transparente no site do que no registro público.
- **BambuBR**: estatuto em texto integral no site, **"não informado" no IPEA**.
- **Ebiobambu**: site funcionando, **nenhum estatuto localizado**.
- **CERBAMBU**: site funcionando, **nenhum estatuto localizado**; a entidade se descreve como *"plataforma"*, e a OSCIP de 1999 é a **BAMCRUS**, separada.
- **RBB**: **nenhum estatuto localizado** e **nenhum CNPJ localizado**.
- **AproBambu/ABRAFIBRAS**: **nenhum site respondendo** (`abrafibras.org.br` e `aprobambu.org.br` retornam erro de conexão).

## 5. A declaração de membros: NÃO DIVULGADO, NÃO ENCONTRADO

**Decisão do soberano, 2026-12-13: não se formula pedido.** O dado se registra como **não divulgado pela entidade** — e a ficha não abre protocolo com
ninguém para obtê-lo. A regra vale para os quatro campos abaixo, e vale igual para todo o eixo.

| dado | status | onde foi buscado | por que fica assim |
|---|---|---|---|
| **número de associados — BambuSC** | **NÃO DIVULGADO** | site, estatuto de 2025, Mapa das OSC | o estatuto fixa categorias e processo de admissão, **não fixa quantidade**; não há obrigação legal de publicar |
| **número de associados — BambuBR** | **NÃO DIVULGADO** | site, estatuto, Mapa das OSC | o quadro é mantido pela Diretoria; admissão por avaliação do conselho |
| **número de associados — Ebiobambu** | **NÃO ENCONTRADO** | site, CNPJ | não há sequer estatuto publicado |
| **quadro social — RBB** | **NÃO ENCONTRADO** | site, Mapa das OSC | **sem CNPJ localizado**; declara-se "organização acadêmica" |
| **atas de assembleia — todas** | **NÃO DIVULGADO** | site e Mapa das OSC das quatro | nenhuma das quatro publica ata |
| **balanço e prestação de contas** | **NÃO LOCALIZADO NAS FONTES CONSULTADAS** | idem | o art. 14 do estatuto da BambuBR exige aprovação anual em assembleia; a ausência nos materiais consultados não prova obrigação de publicação online nem descumprimento |

**A distinção que esta gaveta passa a usar, e não é sinônimo:**

- **NÃO DIVULGADO** — a entidade tem o dado e não o publica. É lacuna de transparência.
- **NÃO ENCONTRADO** — a busca não achou, e pode ser que não exista. É lacuna de registro.
- **NÃO EXISTE** — provado que não há. Só se usa quando há prova: o **CNAE de plantio de bambu**, por exemplo.

**O que sobra, e é público:** o número de associados que a própria entidade divulga por ato próprio — a BambuSC publica **quatro perfis de associados** na
home. **Quatro é o que ela mostra; não é o quadro social.**

## 6. Contagem por CNPJ: o que dá para fazer e o que não dá

| o que se quer | é possível? | como |
|---|---|---|
| quantas empresas **fabricam artefato de bambu** | **aproximado** | CNAE 1629-3/02 — mas o código **agrupa palha, vime e cortiça**; a leitura separada exige nome fantasia e objeto social |
| quantas empresas **plantam bambu** | **não** | **não existe CNAE**; caem em 02.20-9 (madeira plantada) |
| quantas **constroem** em bambu | **não** | caem em construção civil |
| quantas **vendem** bambu | **não** | caem em 46.49-4/99 ou 47.59-8/99 |
| número de CNPJ por UF | **sim, para os 4 CNAE** | base pública de CNPJ, contagem por CNAE e UF |
| número por **tipo de anúncio** (vende colmo, muda, obra, curso) | **não pelo CNPJ** | exigiria leitura de nome fantasia, objeto social e perfil — é onde a varredura de rede social entra |

## 7. O que este documento resolve e o que fica aberto

**Resolve:** onde o estatuto está de fato (site, não IPEA); que existe **um único CNAE** com bambu na produção (`1629-3/02`); que **não existe CNAE de plantio**; que o art. 14 do estatuto da BambuBR exige **aprovação anual de balanço e contas em assembleia ordinária**, sem que atas ou demonstrativos tenham sido localizados nas fontes consultadas (o que não prova obrigação estatutária de publicação online nem descumprimento interno); e que a **RBB não tem CNPJ localizado**.

**Fica aberto, com o motivo:** número de associados de cada entidade (**NÃO DIVULGADO**, por decisão de não formular pedido); CNPJ da RBB (**NÃO ENCONTRADO** — não é *inexistente*); estatuto de Ebiobambu, CERBAMBU, RBB e AproBambu (não localizados nas fontes consultadas); contagem de CNPJ por CNAE e UF (pendente de extração); e a divisão regional dos empreendimentos.

## 8. Condições de observação, separação analítica e referências

- **Período de observação:** consulta cadastral e documental realizada em **13/12/2026** (API IBGE de 1.332 subclasses CNAE, Mapa das OSC/IPEA, sites institucionais e texto integral do estatuto da BambuBR em `bambubr.com/estatuto`, 18.835 caracteres).
- **Separação analítica obrigatória:** registro cadastral (CNPJ), classificação econômica (CNAE), existência de estatuto lido, representatividade efetiva (quadro social) e alcance em redes sociais são grandezas distintas e não equivalentes.

### Referências

- BRASIL. Instituto Brasileiro de Geografia e Estatística (IBGE). *API oficial de Subclasses CNAE 2.3* (`CNAE_subclasses_IBGE_API.json`, 3.648.251 bytes, 1.332 subclasses).
- BRASIL. Instituto de Pesquisa Econômica Aplicada (IPEA). *Mapa das Organizações da Sociedade Civil* — consultas por CNPJ de BambuSC (`07.402.305/0001-79`), BambuBR (`36.690.138/0001-07`), Ebiobambu (`07.353.416/0001-32`) e BAMCRUS (`03.211.130/0001-61`).
- ASSOCIAÇÃO BRASILEIRA DO BAMBU (BambuBR). *Estatuto Social* (texto integral em `bambubr.com/estatuto`, 18.835 caracteres, art. 14). Consulta em 13/12/2026.
- ASSOCIAÇÃO CATARINENSE DO BAMBU (BambuSC). *Estatuto Social* (PDF, 8 p., versão 2025). Consulta em 13/12/2026.
- ASSOCIAÇÃO BRASILEIRA DA INDÚSTRIA E DOS PRODUTORES DE BAMBU E DE FIBRAS NATURAIS (ABRAFIBRAS). *Cadastro Nacional da Pessoa Jurídica* (`20.120.453/0001-69`, CNAE `9411-1/00`). Consulta em 13/12/2026.
