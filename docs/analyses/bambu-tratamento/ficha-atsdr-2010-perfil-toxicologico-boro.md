---
schema: ACERVO_FICHA_R1
tipo_documental: ficha-academica
titulo: "ATSDR 2010: perfil toxicológico do boro — compilação dos efeitos à saúde e derivação dos níveis mínimos de risco (MRL) oral e inalatória"
titulo_original: "Toxicological Profile for Boron"
autores: ["Agency for Toxic Substances and Disease Registry (ATSDR), U.S. Department of Health and Human Services — obra institucional; a folha de rosto não nomeia autor individual (contribuidores nomeados na p. ix)"]
ano: 2010
instituicao: "Agency for Toxic Substances and Disease Registry (ATSDR), U.S. Department of Health and Human Services, Public Health Service"
veiculo: "Toxicological Profile (série da ATSDR); edição final, novembro de 2010"
identificador: "sem-doi-registrado"
paginas: "248 no PDF"
estado_documental: em-revisao-documental
homologacao_automatica: false
versao: 1
data_revisao: 2026-12-08
responsavel_curadoria: Fabio F. Resck
assistencia_documental: "agente de IA, sujeito a revisao humana"
gaveta: bambu-tratamento
frente: BAMBU-TRATAMENTO
fonte_primaria: "PDF de 248 páginas com camada de texto (o SINAL declara 226 páginas com corpo); extração página a página sem declaração de OCR, mas com artefatos de reconhecimento visíveis ('infonnation', 'detennine')"
pacote_fonte_privado: "/Users/fabiotakwara/Documents/GitHub/acervo-soberania-tecnologica/_privado/governanca-operacional/extracoes/boro/fontes_novas/atsdr_tp26/ATSDR_tp26_BORON.pdf"
hash_sha256: "73fe514940090d688cf9c5cb7a0c1928e3afa4eecd97fb24312674fa990f4244"
hash_verificado_em: "2026-12-08"
extracao: "/tmp/lote_tratamento/lote2/pacotes/ATSDR_tp26_BORON/FONTE.md"
extracao_sha256: "cf34f67922e740705bc1f735c99966afacc386ce431a112cf6f5b24616e4d373"
declaracao_ia: "ficha produzida com assistencia de IA a partir de leitura integral da extracao da obra custodiada; conferencia humana pendente"
---

# ATSDR (2010): perfil toxicológico do boro — compilação dos efeitos à saúde e derivação dos níveis mínimos de risco (MRL)

## 1. O que a obra é

Perfil toxicológico institucional do boro e de compostos de boro, publicado pela ATSDR em novembro de 2010, em inglês, com 248 páginas no PDF (fólio impresso i–xx + 1–197 + A-1 a D-2). Não é artigo, não é revisão assinada: é documento de agência que **compila, avalia e interpreta** a literatura toxicológica e epidemiológica disponível e, ao fim, **deriva** valores de referência próprios — os Minimal Risk Levels (MRL). A distinção importa para esta gaveta: quase nenhum número do arquivo foi medido pela ATSDR; cada número foi medido por um estudo de terceiro, ou calculado por modelo, e o perfil declara qual é qual.

A obra se apresenta como avaliação por pares e não exaustiva:

> "The ATSDR toxicological profile succinctly characterizes the toxicologic and adverse health effects infonnation for these toxic substances described therein. Each peer-reviewed profile identifies and reviews the key literature that describes a substance's toxicologic properties. Other pertinent literature is also presented, but is described in less detail than the key studies. The profile is not intended to be an exhaustive document; however, more comprehensive sources of specialty information are referenced."
> (PDF p. 5; fólio v)

O "infonnation" da citação é erro de reconhecimento do arquivo, não do original: a extração grafa assim ao longo de todo o perfil ("detennine", "infonnation"), e a citação preserva o erro.

O painel de revisão externa é nomeado (Michael Dourson, Curtis Eckhert, Joseph Landolph), com uma ressalva que o próprio documento faz:

> "The citation of the peer review panel should not be understood to imply its approval of the profile's final content. The responsibility for the content of this profile lies with the ATSDR."
> (PDF p. 11; fólio xi)

Esta edição substitui o draft de outubro de 2007 (PDF p. 3; fólio iii). O objeto é o elemento boro e seus compostos — ácido bórico, borax (tetraborato dissódico decaidratado), tetraborato pentahidratado, borato anidro, óxido de boro, trifluoreto/tricloreto/tribrometo de boro e diborano —, com foco em saúde humana e exposição ambiental e ocupacional. Não há DOI impresso; o SINAL.json registra sha256 do PDF e da extração, e ambos conferem com os arquivos lidos.

## 2. O nível mínimo de risco (MRL): o indicador que a obra deriva

O eixo principal não é "o boro faz mal"; é **a construção de um nível de exposição abaixo do qual nenhum efeito adverso não carcinogênico foi observado**, com duração e via declaradas. O MRL é definido no capítulo 2:

> "MRL is defined as an estimate of daily human exposure to a substance that is likely to be without an appreciable risk of adverse effects (noncarcinogenic) over a specified duration of exposure."
> (PDF p. 33; fólio 13)

Três MRLs são derivados para o boro, e três não são. A assimetria é o dado mais importante da obra para quem for usá-la:

- **MRL inalação aguda (≤14 dias): 0,3 mg boro/m³.**
  > "An MRL of 0.3 mg/m3 has been derived for acute-duration inhalation exposure (14 days or less) to boron."
  > (PDF p. 33; fólio 13)

  O ponto de partida é humano e sensorial, não animal e histológico: secreção nasal aumentada em voluntários que se exercitam. O NOAEL é 0,8 mg/m³ e o LOAEL mínimo, 1,5 mg/m³:
  > "An acute-duration inhalation MRL of 0.3 mg boron/m3 was derived using the NOAEL of 0.8 mg boron/m3 associated with a minimal LOAEL of 1.5 mg/m3 for increased nasal secretions in exercising volunteers.  The NOAEL of 0.8 mg/m3 was divided by an uncertainty factor of 3 (100.5 for human variability in the pharmacodynamic response to boron)."
  > (PDF p. 35; fólio 15)

  Note o denominador: fator de incerteza 3 apenas, porque o dado é humano; a obra rejeita expressamente a coorte ocupacional de Wegman como base do MRL por não permitir NOAEL confiável (PDF p. 34; fólio 14).

- **MRL oral agudo (1–14 dias): 0,2 mg boro/kg/dia.** Ponto de partida animal, com fator 100.
  > "An acute-duration oral MRL of 0.2 mg boron/kg/day was derived using the NOAEL of 22 mg boron/kg/day associated with a LOAEL of 44 mg boron/kg/day for increased incidence of external, visceral, and cardiovascular malformations and reduced body weight in the fetuses of rabbits administered boric acid via gavage on gestation days 6–19. The NOAEL of 22 mg boron/kg/day was divided by an uncertainty factor of 100 (10 for interspecies extrapolation and 10 for human variability)."
  > (PDF p. 38; fólio 18)

  O estudo-fonte é Price et al. 1996b, 30 coelhas New Zealand white por grupo, gavage de 0, 62,5, 125 ou 250 mg ácido bórico/kg/dia (= 0, 11, 22 ou 44 mg boro/kg/dia), dias de gestação 6–19 (PDF p. 37; fólio 17).

- **MRL oral intermediário (15–364 dias): 0,2 mg boro/kg/dia.** Ponto de partida é modelo, não NOAEL observado — BMDL05 de 10,3 mg boro/kg/dia, com fator de incerteza específico do boro, 66:
  > "The BMDL05 of 10.3 mg boron/kg/day was divided by a chemical-specific uncertainty factor of 66 (3.3 for toxicokinetic extrapolation from animals to humans, 3.16 for toxicodynamic extrapolation from animals to humans, 2.0 for variability in human toxicokinetics, and 3.16 for variability in human toxicodynamics) (see Appendix A for derivation of the chemical-specific uncertainty factor) resulting in an intermediate-duration oral MRL of 0.2 mg boron/kg/day."
  > (PDF p. 40; fólio 20)

- **MRL oral crônico: não derivado.**
  > "A chronic-duration oral MRL, based on results from the chronic oral toxicity studies in animals, was not derived."
  > (PDF p. 41; fólio 21)

  A justificativa declarada é que o NOAEL crônico de atrofia testicular e efeitos sistêmicos em ratos (24 mg boro/kg/dia) é mais alto que os LOAELs desenvolvimentais de 13–13,6 mg boro/kg/dia que sustentam o MRL intermediário — logo, o intermediário cobriria o crônico (PDF p. 41).

- **MRL inalação intermediário e crônico: não derivados**, por base inadequada (PDF p. 36; fólio 16).

Coerente com o MRL oral, e derivado do mesmo ponto de partida, a obra registra a referência da EPA:

> "EPA has established an oral reference dose (RfD) of 0.2 mg/kg/day based on decreased fetal weight in a developmental study in Sprague-Dawley rats orally exposed to boric acid from gestation days 0 to 20 (IRIS 2007)."
> (PDF p. 187; fólio 167)

A coincidência numérica (0,2 mg/kg/dia em ATSDR e EPA) tem explicação declarada: o Apêndice A registra que a ATSDR usou os fatores de incerteza químicos específicos que a EPA já havia derivado para o RfD crônico, porque o efeito crítico e o ponto de partida são os mesmos (PDF p. 228; fólio A-11). Ou seja, **a margem que separa o MRL da dose que produziu efeito em rato é uma escolha de política de extrapolação, não um achado experimental**.

Sobre **EMEG** (Environmental Media Evaluation Guide): esta obra **não declara EMEG em nenhuma página** — a expressão não ocorre no texto. Os valores de triagem que ela efetivamente traz são os MRLs e a Tabela 8-1 (EPA health advisories e DWEL, WHO, ACGIH, NIOSH, OSHA). Quem precisar de EMEG para solo ou água não o encontra aqui.

## 3. Como a obra compila: conversão, estudo-fonte e corte de cada número

O perfil não argumenta; ele normaliza. Três operações de método organizam todos os números do arquivo, e é delas que depende a leitura correta de qualquer valor isolado.

**a) Conversão para boro.** As doses da literatura vêm em mg do composto (ácido bórico, borax, óxido). O perfil converte tudo para mg de boro por razão de massa molar, e declara os fatores:

> "Thus, the dose adjustment factors are 0.175 for boric acid, 0.113 for disodium borate decahydrate, 0.151 for disodium borate pentahydrate, 0.215 for anhydrous borate, and 0.155 for boron oxide."
> (PDF p. 30; fólio 10)

Isso significa que qualquer número em mg/kg/dia neste documento é **mg de boro**, não mg de ácido bórico. Comparar um valor do perfil com uma dosagem de produto comercial sem aplicar 0,175 erra por cerca de 5,7 vezes (1 ÷ 0,175, aritmética desta ficha).

**b) Estudo-fonte e corte.** Cada valor é rastreável a um estudo com população, via, duração e forma química declaradas. Os principais, na ordem em que sustentam os MRLs: Cain et al. 2004 e 2008 (humanos, voluntários, exposição controlada por 20 e 47 minutos, borato de sódio e ácido bórico); Price et al. 1996b (coelhas prenhes, gavage, GD 6–19); Heindel et al. 1992 e Price et al. 1996a (ratas e camundongos prenhes, dieta, GD 0–20 / 0–17); Allen et al. 1996 (modelagem de dose de referência sobre os dois anteriores); Weir e Fisher 1972 (ratos e cães, dieta, 2 anos, e estudo de 3 gerações); NTP 1987/Dieter 1994 (camundongos, dieta, 14 dias e 2 anos); Wegman et al. 1994 e Garabrant et al. 1984/1985 (coortes ocupacionais de borax). A Tabela 3-2 ("Levels of Significant Exposure to Boron - Oral", PDF p. 62–85; fólio 42–65) é o instrumento dessa rastreabilidade: uma linha por estudo, com NOAEL, LOAEL e LOAEL sério em mg/kg/dia, espécie, via (F = ração, G = gavage, W = água) e duração.

**c) Modelo onde não há NOAEL.** Para o efeito mais sensível (peso fetal), o perfil não usa um NOAEL observado, e sim o BMDL05 combinado de dois estudos, calculado por Allen et al. (1996) com modelo de potência contínuo, resposta de 5%:

> "AFAK = (1.00 x 0.92 x 67.6) / (66.1 x 0.95 x 0.303)"
> (PDF p. 229; fólio A-12)

A expressão é o fator de extrapolação toxicocinética animal→humano: clearance renal e peso corporal de ratas prenhes (1,0 mL/min; 0,303 kg) e de mulheres (66,1 mL/min; 67,6 kg), com frações de absorção gastrointestinal de 0,95 (rato) e 0,92 (humano); resultado 3,3, arredondado no fator total de 66. A Tabela A-1 (PDF p. 227; fólio A-10) traz o BMD e o BMDL para cada desfecho modelado — o combinado de peso fetal com resposta de 5% é BMD 13,7 e BMDL 10,3 mg/kg/dia.

**d) Natureza do dado, por tipo.** O perfil distingue, ainda que de forma dispersa: **medido em humano** (irritação e secreção nasal em voluntários; sintomas e FEV1 em coortes ocupacionais; casos de intoxicação); **medido em animal** (malformações e peso fetal em coelhas, ratas e camundongos; atrofia testicular em ratos e cães); **derivado** (MRL, RfD, valores de água potável, TLV/PEL); **modelado** (BMDL05). Nenhum MRL é valor medido: todos são quociente entre um ponto de partida e um fator de incerteza declarado.

## 4. Números com sujeito e unidade

Uma linha por número. "Derivado" indica valor calculado pela agência; "medido" indica valor observado no estudo citado; "modelado" indica resultado de análise de dose-resposta.

| Valor | Unidade | Sujeito / natureza do dado | Página |
|---|---|---|---|
| 0,3 | mg boro/m³ | MRL inalação aguda (≤14 d); derivado de NOAEL humano ÷ 3 | PDF 33, 35, 187 (fólio 13, 15, 167) |
| 0,8 / 1,5 | mg boro/m³ | NOAEL / LOAEL mínimo para secreção nasal; 12 voluntários homens 20 min e 6+6 voluntários 47 min, exercício (medido em humano) | PDF 34–35 (fólio 14–15) |
| 0,2 | mg boro/kg/dia | MRL oral agudo (1–14 d); derivado de NOAEL 22 ÷ 100 | PDF 38 (fólio 18) |
| 22 / 44 | mg boro/kg/dia | NOAEL / LOAEL para malformações externas, viscerais e cardiovasculares e peso fetal; coelhas NZW, gavage, GD 6–19 (medido em animal) | PDF 37–38 (fólio 17–18) |
| 0,2 | mg boro/kg/dia | MRL oral intermediário (15–364 d); derivado de BMDL05 10,3 ÷ 66 | PDF 40 (fólio 20) |
| 10,3 | mg boro/kg/dia | BMDL05 combinado para peso fetal (BMR 5%); modelo sobre Heindel 1992 + Price 1996a (modelado) | PDF 40, 227 (fólio 20, A-10) |
| 10 | mg boro/kg/dia | NOAEL observado para peso fetal e malformações esqueléticas; ratas, dieta, GD 0–20 (medido em animal) | PDF 40, 226 (fólio 20, A-9) |
| não derivado | — | MRL oral crônico; declarado não derivado | PDF 41 (fólio 21) |
| 24 / 81 | mg boro/kg/dia | NOAEL / LOAEL crônico para atrofia testicular, hematológico, dérmico e peso; ratos, 2 anos (medido em animal) | PDF 40–41 (fólio 20–21) |
| 30 | mg boro/kg/dia | NOAEL reprodutivo (atrofia testicular); ratos, estudo de 3 gerações (medido em animal) | PDF 39 (fólio 19) |
| ≥26 | mg boro/kg/dia | LOAEL para histologia testicular e espermatogênese; ratos, camundongos e cães, exposição intermediária (medido em animal) | PDF 39 (fólio 19) |
| 13–13,6 | mg boro/kg/dia | LOAEL para peso fetal e malformações esqueléticas; ratas, GD 0–20 (medido em animal) | PDF 39–40 (fólio 19–20) |
| 0,2 | mg/kg/dia | RfD oral da EPA (crônico); ratas Sprague-Dawley, GD 0–20 (derivado, agência externa) | PDF 187 (fólio 167) |
| 4 / 0,9 / 1 | mg/L | Valores de triagem da EPA em água potável: 1 dia e 10 dias (criança de 10 kg) e exposição de vida inteira (derivado) | PDF 27 e 191 (fólio 7 e 171) |
| 7 | mg/L | DWEL da EPA para boro (derivado) | PDF 191 (fólio 171) |
| 0,5 | mg/L | Guia de qualidade de água potável da WHO (derivado, agência externa) | PDF 189 (fólio 169) |
| 15 | mg/m³ | PEL da OSHA para óxido de boro, poeira total, 8 h — unidade em massa de óxido, não de boro (derivado) | PDF 190 (fólio 170) |
| 0,175 | adimensional | Fator de conversão ácido bórico → boro (derivado por razão de massa molar) | PDF 30 (fólio 10) |
| 0,23 / 0,21 | % | Absorção percutânea de 1,8 mL de solução 5% de ácido bórico e de borax, 24 h; voluntários (medido em humano) | PDF 109 (fólio 89) |
| 93,9 | % | Recuperação urinária em 96 h de dose oral de ácido bórico; 3 voluntários (medido em humano) | PDF 109, 121 (fólio 89, 101) |
| 13,4 (4–27,8) | h | Meia-vida plasmática em 9 casos de intoxicação por ácido bórico (medido em humano) | PDF 110 (fólio 90) |
| 1 | mg/dia | Ingestão média diária de boro na dieta, adulto nos EUA (estimado em estudo de consumo) | PDF 23 e 171 (fólio 3 e 151) |
| 2–3 / 5–6 / 15–20 | g | Dose letal mínima ingerida de boro (como ácido bórico): lactentes / crianças / adultos (relato de casos) | PDF 31 (fólio 11) |
| 50 / 59,3 | g/L a 25 °C | Solubilidade em água: ácido bórico / borax (medido, compilação HSDB) | PDF 143–144 (fólio 123–124) |
| 67,6 | kg | Peso corporal humano usado na derivação do fator toxicocinético (dado de estudo) | PDF 229 (fólio A-12) |

## 5. O que a obra prova, e o que ela não prova

**O que ela demonstra, com o próprio recorte:**

- Que o efeito crítico do boro por via oral é o desenvolvimento fetal, e que o peso fetal cai antes de aparecerem malformações: 7–15% de redução de peso fetal médio por ninhada em todas as doses tratadas de ratas (PDF p. 225; fólio A-8).
- Que a exposição inalatória tem efeito crítico sensorial em humanos — aumento de massa de secreção nasal a 1,5 mg boro/m³, não a 0,8 mg/m³, em exposições de 20 a 47 minutos (PDF p. 35).
- Que a absorção oral é quase completa (93,9% recuperados na urina em 96 h) e a dérmica, em pele íntegra, é desprezível (0,23 e 0,21%), mas sobe com pele lesada (PDF p. 109 e 111).
- Que o boro não se acumula de forma ampla: distribui-se pela água corporal, acumula em osso (cerca de 3× o tecido mole em ratos) e é eliminado sobretudo por via renal, com meia-vida de 13,4 h (PDF p. 110).
- Que IARC, NTP e EPA não classificaram o boro como carcinogênico (PDF p. 33; fólio 13).

**O que ela não prova:**

- **Não prova que 0,2 mg/kg/dia seja seguro para o feto humano.** É extrapolação de rato e coelho com fator 66 ou 100. Estudos humanos de fertilidade existem e são numerosos — Sayli, Chang, Liu, Robbins, Whorton —, mas a obra declara por que eles não sustentam dose-resposta:
  > "While the human survey database is extensive in that large populations with chronic exposure durations were sampled from multiple locations (Chang et al. 2006; Liu et al. 2006a, 2006b; Robbins et al. 2008; Sayli 1998a, 1998b, 2003; Sayli et al. 1998; Whorton et al. 1994), they are limited for informing dose response relationships for reproductive effects.  Specifically, the reliance on questionnaires and lack of clinical observations, absence of an appropriate comparison population (Robbins et al. 2008; Whorton et al. 1994), or low confidence in estimates of personal or group boron exposure (Liu et al. 2006a, 2006b) preclude these data from providing a basis for deriving an oral MRL."
  > (PDF p. 99; fólio 79)

  O estudo humano com exposição quantificada que o perfil relata é Liu et al. 2006a/2006b: 176 e 195 homens chineses expostos a 13–430 mg boro/dia, sem diferença significativa em qualidade ou motilidade espermática (PDF p. 98; fólio 78) — e é justamente esse o dado que o perfil considera de baixa confiança quanto à estimativa de exposição.
- **Não prova nada sobre via dérmica como base de MRL**: não existe MRL dérmico, por ausência de metodologia declarada pela agência (PDF p. 33).
- **Não prova efeito crônico humano nem carcinogenicidade**; o MRL crônico não foi derivado.
- **Não mede nada em madeira, bambu ou preservante** — a obra não trata do tema (ver Limite).
- **Não é norma**: o próprio apêndice adverte que MRL não define nível de limpeza ou de ação (PDF p. 218; fólio A-1). MRL é triagem, não limite legal; e a Tabela 8-1 reúne limites legais de outras agências, que respondem a outras perguntas.

Há ainda uma incoerência interna que a ficha registra sem corrigir: ao discutir exposição intermediária e crônica por inalação, o texto afirma que o MRL agudo "de 0.01 mg boron/m3" seria protetor (PDF p. 36; fólio 16) e repete o valor duas linhas adiante, quando o MRL agudo derivado e reafirmado no capítulo 8 é 0,3 mg/m³. Um dos dois números está errado no original; a ficha não escolhe por conta própria.

## 6. Por que ela vale para quem trata bambu no Brasil

A obra não fala de bambu. Vale pelo que entrega de metainformação utilizável, e vale sobretudo por três coisas:

**1. Dá o nível de referência com unidade e via.** Para quem impregna bambu com borato (ácido bórico, borax, octaborato dissódico), o número que governa a avaliação de risco não carcinogênico é 0,2 mg boro/kg/dia por via oral, com 0,3 mg boro/m³ para poeira inalada em exposição curta. São valores externos, não doses internas, e o denominador é kg de peso corporal por dia, no primeiro caso, e m³ de ar, no segundo. Confundir os dois — ou comparar 0,3 mg boro/m³ com o PEL de 15 mg/m³ de óxido de boro — é erro de unidade que a ficha registra aqui para não ser repetido: as duas grandezas não estão na mesma base mássica.

**2. Dá o fator de conversão que falta nas fichas técnicas de produto.** Preservante vendido como "ácido bórico 99%" tem de ser convertido: 1 g de ácido bórico = 0,175 g de boro. Sem esse fator, a comparação com qualquer valor desta obra (que é toda em boro) superestima a exposição em cerca de 5,7 vezes (1 ÷ 0,175). Para o borax decaidratado o fator é 0,113; para o pentahidratado, 0,151; para o óxido, 0,155.

**3. Dá o perfil toxicológico que explica o comportamento do preservante no corpo e na oficina.** A solubilidade alta em água (50 g/L para o ácido bórico, 59,3 g/L para o borax, a 25 °C) é a base físico-química de por que o borato é móvel — a obra não mede lixiviação de madeira tratada, mas fornece o dado que qualquer discussão de lixiviação pressupõe. A absorção dérmica baixíssima em pele íntegra, e alta em pele lesada, é dado operacional direto: manuseio de solução concentrada com as mãos cortadas não é o mesmo que com pele sã (PDF p. 109 e 111). E a excreção urinária rápida, com meia-vida de 13,4 h, explica por que urina é o marcador de exposição usado nas coortes ocupacionais de borax (PDF p. 110, 121).

Para dimensionar a margem, usando o peso que a própria obra usa na derivação: 0,2 mg/kg/dia × 67,6 kg = 13,5 mg/dia (aritmética desta ficha; a obra não faz essa conversão para o MRL). A ingestão média de um adulto norte-americano é 1 mg/dia (PDF p. 23) — ou seja, o nível de referência fica cerca de uma ordem de grandeza acima da ingestão dietética de fundo, e muito abaixo das doses que produziram efeito em animais. É essa distância que dá sentido ao uso do MRL como triagem: ele não descreve o que acontece no uso normal, descreve o limite até onde não se observou efeito.

## Limite desta ficha

- **Leitura por blocos, não integral linha a linha.** Li o front matter, os capítulos 1 e 2, a seção 3.4 (toxicocinética), as páginas de abertura e de rodapé da Tabela 3-2, o capítulo 6 (exposição), o capítulo 8 e o Apêndice A. O corpo do capítulo 3 (discussão estudo a estudo, fólio 23–87), o capítulo 5 (produção e uso, exceto as páginas lidas), o capítulo 7 (métodos analíticos), as referências (fólio 173–190), o glossário e o índice não foram lidos página a página. Um número de estudo específico do capítulo 3 pode ter escapado.
- **EMEG não existe nesta obra.** A expressão não ocorre uma vez sequer no texto. Se a gaveta precisa de EMEG, precisa de outro documento da ATSDR (guias de saúde pública), não deste perfil. O que há são MRLs, RfD, health advisories e DWEL.
- **Nenhum conteúdo sobre preservação de madeira ou bambu.** "Preserv" não ocorre; "wood" aparece apenas em compósitos de madeira e como retardante de chama (PDF p. 148, 155). Não há taxa de retenção, norma de preservante, ensaio de lixiviação nem avaliação de madeira tratada.
- **Tabelas parcialmente ilegíveis na extração.** Na Tabela 3-2 e na Tabela 8-1, as colunas saem embaralhadas: valores numéricos aparecem no topo da página, separados das linhas de espécie e de agência. Por isso os valores da Tabela 8-1 foram conferidos contra o texto corrido do capítulo 1 (PDF p. 27) sempre que possível; a associação "Lifetime / 10-4 Cancer risk → 1 mg/L / No data" na Tabela 8-1 (PDF p. 191) não pôde ser resolvida com segurança pela extração, e a ficha não a afirma como par certo.
- **Incoerência interna registrada, não resolvida:** o "0.01 mg boron/m3" de PDF p. 36 contra o "0,3 mg/m3" de PDF p. 33, 35 e 187.
- **Erros de reconhecimento no texto extraído** ("infonnation" por "information", "detennine" por "determine", "born" por "boron"), o que indica degradação de camada de texto; o SINAL.json não declara OCR. A Tabela 6-4 traz "0.078±0.04 (f)" para 14–18 anos, valor implausível frente às demais linhas — provável erro de impressão ou de extração, não usado nesta ficha.
- **Duas grandezas aritméticas desta ficha estão marcadas como tal** (13,5 mg/dia e o fator 5,7): não são números da obra.
- **Pendente de conferência humana:** a literalidade de cada citação contra o PDF original, que esta ficha não abriu por regra do lote.

## Autoria, assistência e responsabilidade

A obra é institucional: a ATSDR assina o conteúdo, e o perfil declara que a responsabilidade pelo conteúdo é da agência, não do painel de revisão (PDF p. 11). Os contribuidores nomeados são Malcolm Williams, Moiz Mumtaz, Mike Fay, Franco Scinicariello e Kim Jenkins, da ATSDR, com Mike Lumpkin, Lara Chappell e Peter R. McClure, da SRC, Inc. (PDF p. 9; fólio ix); a folha de rosto não nomeia autor individual, e esta ficha não presume homônimo nem atribuição autoral.

Esta ficha foi produzida por agente de IA a partir da leitura da extração integral custodiada, com seleção de citações e conferência de literalidade por script; não houve conferência contra o PDF original. A seleção interpretativa, a perspectiva e a responsabilidade pela versão publicada permanecem com o autor.
