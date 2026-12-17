---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Parecer Teco — versão 7 do estado da arte estrutural (rodada 1, rodada 1, abertura, esforço high) — REPROVADO"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
auditor: "Teco (codex exec, gpt-6-luna, esforço high)"
data_auditoria: 2026-12-17
responsavel_curadoria: Fabio Takwara
fonte_primaria: "ESTADO_DA_ARTE_ESTRUTURAL_V7.md — documento único, 100 fichas custodiadas + 2 externas"
---

# PARECER TECO — v7 do estado da arte (documento único)
AUDITORIA: ESTADO_DA_ARTE_ESTRUTURAL_V7.md  
MODELO: gpt-6-luna (esforço high)  
DATA: 2026-12-17

## Veredito
VEREDITO: REPROVADO  
Há erros de sujeito, condição, interpretação normativa e contagem, além de bastidor explícito que impede a leitura como primeira edição.

## Bastidor remanescente

| Linha | Trecho | Por que é bastidor | Correção proposta |
|---|---|---|---|
| 8 | `versao: 7` | Identifica a peça como versão posterior, em conflito com a premissa de documento único escrito como primeira edição. | Remover a versão do front matter. |
| 14 | `marca de conferência`, `PASS`, `FIEL`, `FIEL_COM_RESSALVA` | Expõe estados de revisão e categorias internas de conferência. | Remover o campo de fidelidade e os estados de produção do front matter. |
| 22–26 | “marca que diz o que foi conferido”; “dezessete obras estão em revisão de ficha e seis trazem ressalva” | A nota de leitura relata a situação da curadoria e da conferência. | Descrever somente a organização do documento e como ler citações e números. |
| 357 | “Uma busca fora do acervo localizou cinco obras… Uma entrou” | Narra a busca e a incorporação de uma obra ao corpus. | Expor apenas o limite documental relevante ao leitor, sem cronologia de entrada. |

A nota explicativa da bibliografia e as marcas bibliográficas de conferência foram tratadas como exceções permitidas pelo brief.

## Achados

### E01 — Umidade: número atribuído ao material e à propriedade errados
- Gravidade: bloqueante
- Tipo: SUJEITO
- Onde: Parte I, § “O número não é do bambu…”, linha 39.
- O texto diz: “O módulo de elasticidade de uma tábua de bambu cai 20,5%… 28,4%… 41,5%” e cita `ficha-efecto-humedad-guadua-gutierrez-2014` (p. 94).
- A ficha diz: O artigo de Gutiérrez ensaia resistência à **tração paralela às fibras** em *Guadua angustifolia*; não apresenta esses resultados de MOE de tábua. A paginação impressa é pp. 245–250; a ficha registra que, entre 11% e 20% de umidade, a resistência à tração não varia de modo importante (pp. 248–249).
- A fonte diz: A página 94 não pertence à paginação do artigo citado, que tem seis páginas impressas. Não há nessa referência uma página que feche o número, o sujeito e a unidade alegados.
- Por que é defeito: A afirmação numérica não fecha com a ficha nem com a página citada; a evidência disponível descreve outro ensaio e outro resultado.
- Correção proposta: Retirar essa série e substituí-la por resultado de MOE com ficha, condição de umidade e página verificáveis; se a intenção era resumir Gutiérrez, relatar o ensaio de tração e sua faixa de umidade.

### E02 — Tratamento térmico: percentuais com bases diferentes não declaradas
- Gravidade: maior
- Tipo: VALOR
- Onde: Parte I, § “O que o calor faz…”, linha 97.
- O texto diz: “A tração longitudinal sem tratamento é 247,6 MPa. A 150 °C por 24 h, ela perde 26%. A 175 °C… em 3 h a perda é de 17%…”
- A ficha diz: A Tabela 5.7 dá 247,6 MPa a 25 °C, 190,6 MPa a 150 °C/24 h e 198,0 MPa a 175 °C/3 h (pp. 181–183). A tese compara certas condições de 24 h com 100 °C/24 h e as de 3 h com 100 °C/3 h, não necessariamente com 247,6 MPa.
- A fonte diz: 190,6 MPa equivale a queda de cerca de 23% frente a 247,6 MPa, não 26%; 198,0 MPa equivale a cerca de 20%, não 17%. Os percentuais citados fecham com referências de mesma duração distintas do valor de 25 °C.
- Por que é defeito: O parágrafo abre com o valor não tratado e deixa o leitor concluir que todos os percentuais usam essa mesma base.
- Correção proposta: Declarar a referência de cada percentual. Se a comparação for com a condição não tratada, recalcular as quedas; se for com 100 °C de mesma duração, nomear esse controle.

### E03 — “Unconservative” explicado no sentido oposto
- Gravidade: bloqueante
- Tipo: INVERSAO
- Onde: Parte I, § “O que a norma permite calcular”, linha 219.
- O texto diz: A formulação de flambagem “may be unconservative”, como aviso de que pode “estar a favor da segurança, isto é, subestimando o risco”.
- A ficha diz: O manual comenta que a capacidade de flambagem pode ser “unconservative” porque não é reduzida por um fator de segurança do material (p. 15).
- A fonte diz: O mesmo item do manual aponta a ausência desse fator como motivo do risco: a previsão pode não ser suficientemente conservadora. O marcador da fonte é p. 15.
- Por que é defeito: “Unconservative” aqui não significa que a norma protege em excesso; indica risco de capacidade superestimada ou segurança insuficiente.
- Correção proposta: Dizer que a formulação pode ser não conservadora e levar a uma estimativa de capacidade de flambagem insegura.

### E04 — Ensaio sísmico atribuído a norma brasileira e página que não fecha
- Gravidade: maior
- Tipo: PAGINA
- Onde: Parte I, § “O desempenho sísmico…”, linhas 296 e 308; repetição no glossário, linhas 552–555.
- O texto diz: A deriva é 7,6‰ contra o limite de 7‰ “que a norma brasileira de concreto armado admite”; cita a ficha na p. 4. A linha 308 repete a comparação sem citação.
- A ficha diz: O artigo usa o Regulamento Nacional de Edificações do Peru, RNE, e afirma que 7,6/1000 excede o limite de 7/1000 para concreto armado; a deriva é calculada na p. 110 (PDF p. 12). O limite de bambu ou madeira é 10/1000.
- A fonte diz: O próprio artigo chama 7,6/1000 admissível para bambu/madeira, mas não para concreto armado (p. 110; PDF p. 12).
- Por que é defeito: A comparação numérica é compatível com a fonte, mas a jurisdição foi trocada e “p. 4” não leva à página que contém a deriva e o limite. A repetição em 308 ainda omite a referência.
- Correção proposta: Atribuir o limite ao RNE peruano, citar a página original/PDF correta e manter a ressalva de que 7,6/1000 excede o limite de concreto, mas não o de bambu/madeira.

### E05 — A contagem de casos sísmicos externos não fecha
- Gravidade: maior
- Tipo: COBERTURA
- Onde: Parte I, § “O desempenho sísmico…”, linha 304.
- O texto diz: “Há quatro casos fora do acervo”, mas enumera um pórtico na China, uma habitação na Índia e um modelo no Paquistão.
- A ficha diz: A obra Zhu & Lv (2012), a obra Vengala & Rao (2020) e a reportagem sobre Lari et al. (2021) correspondem aos três casos descritos nesse parágrafo.
- A fonte diz: A lista do próprio texto identifica três sistemas, não quatro.
- Por que é defeito: A contagem anunciada não corresponde aos casos enumerados, e o texto não identifica um quarto caso.
- Correção proposta: Trocar “quatro” por “três” ou nomear e referenciar o quarto caso.

### E06 — Ausências declaradas contra 102 obras, embora duas sejam só externas e resumidas
- Gravidade: maior
- Tipo: OMISSAO
- Onde: Parte I, § “O que estas obras juntas revelam”, linhas 325, 327, 337 e 339.
- O texto diz: As ausências são afirmadas “contra as 102 fontes citadas”; em seguida diz “nenhuma das 100 obras” em alguns tópicos.
- A ficha diz: As duas referências externas são Zhu & Lv (2012) e Vengala & Rao (2020), ambas descritas na bibliografia como resumo lido e fonte não custodiada.
- A fonte diz: O documento não registra leitura integral dessas duas fontes; portanto, não fecha a afirmação de ausência para as 102 obras.
- Por que é defeito: O alcance da evidência muda entre 100 obras custodiadas e 102 entradas citadas, sem delimitação estável.
- Correção proposta: Limitar as afirmações negativas às 100 obras examinadas integralmente e separar as duas referências externas não custodiadas.

### E07 — Hipótese química apresentada como resultado medido
- Gravidade: maior
- Tipo: FATO
- Onde: Parte I, § “O que estas obras juntas revelam”, linha 327.
- O texto diz: O meio alcalino ataca lignina e hemicelulose, a fibra perde resistência ao longo de meses e anos e “o ataque […] começa no primeiro dia”.
- A ficha diz: A ficha de Sasahara registra ensaio de aderência em taliscas tratadas por bórax e comparação com literatura; não registra ensaio longitudinal de degradação alcalina ou perda de resistência ao longo do tempo (PDF pp. 53–57).
- A fonte diz: A citação de Sasahara na p. 21 é uma afirmação textual sobre incompatibilidade do pH, não uma medição temporal própria que demonstre início, mecanismo e perda de resistência.
- Por que é defeito: Uma afirmação de literatura é convertida em resultado experimental estabelecido e usada para preencher justamente uma lacuna que o texto declara não medida.
- Correção proposta: Identificar como mecanismo reportado na literatura, atribuir a fonte que o sustenta e distinguir explicitamente essa hipótese da ausência de ensaio longitudinal no corpus.

### E08 — Termos sem explicação na primeira ocorrência
- Gravidade: menor
- Tipo: DIDATICA
- Onde: Parte I, linhas 61 e 69.
- O texto diz: “lamelas — tiras retangulares cortadas do colmo para virar pano” e, logo adiante, usa “scrimber” em “colunas curtas de scrimber”.
- A ficha diz: Cerrón-Oyague descreve amostras/tiras e maturidade anatômica (p. 5); Goonewardena é uma revisão sobre colunas de scrimber (pp. 3, 9–11).
- A fonte diz: As fontes não definem “pano” como produto nem substituem uma explicação do que é scrimber para o leitor iniciante.
- Por que é defeito: “Virar pano” confunde a forma do produto; “scrimber” aparece sem explicação na Parte I e só é definido no glossário, muito depois.
- Correção proposta: Definir lamela como tira usada em painel ou laminado e explicar scrimber na primeira ocorrência, antes de apresentar os números.

### E09 — Metadados misturam contagens e estados de conferência
- Gravidade: menor
- Tipo: COBERTURA
- Onde: Front matter, linha 14; nota de leitura, linhas 22–26.
- O texto diz: “100 das 100 com marca de conferência” e mistura `PASS`, `REVISAO`, “área vizinha”, `FIEL` e `FIEL_COM_RESSALVA`; a nota resume 17 revisões e seis ressalvas.
- A ficha diz: A bibliografia tem 102 entradas, com duas externas sem marca; a nota da bibliografia informa 102 entradas e identifica as duas externas.
- A fonte diz: Os estados aparecem como dois conjuntos de rótulos no mesmo campo, sem explicar se são categorias equivalentes ou classificações diferentes.
- Por que é defeito: A soma pode ser reconstruída como dois grupos, mas o campo não deixa claro que os rótulos pertencem a sistemas distintos; além disso, esse resumo interno é bastidor fora da exceção bibliográfica.
- Correção proposta: Excluir a métrica do front matter; preservar, se necessário, apenas a informação documental explicativa na nota bibliográfica permitida.

### E10 — Seção de borda vira enumeração obra a obra
- Gravidade: menor
- Tipo: ESTILO
- Onde: Parte I, § “Revisões e trabalhos de borda”, linhas 310–321.
- O texto diz: “O corpus inclui seis revisões e doze trabalhos de borda” e apresenta uma lista de obras por autor e tema.
- A ficha diz: As fontes citadas são revisões, trabalhos de ensino, secagem, fibras e bioengenharia, com escopos distintos.
- A fonte diz: A seção organiza referências individualmente, sem formular uma conclusão que as compare além de “não mede colmo, lâmina, ligação ou elemento”.
- Por que é defeito: A seção se aproxima de resenha obra por obra e quebra a arquitetura de títulos que nomeiam afirmações.
- Correção proposta: Organizar por conclusão de cobertura — por exemplo, revisões sem dado primário e estudos fora do elemento estrutural — e manter só os exemplos necessários.

## Amostra numérica

| Seção | Conferidas | Fecharam | Não fecharam |
|---|---:|---:|---:|
| Abertura e norma | 3 | 2 | 1 |
| Colmo, nó e propriedades | 15 | 15 | 0 |
| Calor, torção e dinâmica | 3 | 2 | 1 |
| Aderência e concreto | 5 | 5 | 0 |
| Engenheirados e indústria | 5 | 5 | 0 |
| Classificação e sismo | 3 | 2 | 1 |
| **Total** | **34** | **31** | **3** |

**Grupos conferidos — sujeito, condição, unidade e página:**

1. Guadua, flexão normativa a 12% de umidade: 15 e 5 MPa, Marçal, p. 122 — fechou.
2. Tábua/“módulo de elasticidade”, três teores de umidade: 20,5%, 28,4%, 41,5%, p. 94 — não fechou: sujeito, propriedade e página não correspondem à ficha citada.
3. ISO 22156, FS longitudinal e fendilhamento: 2 e 4, pp. 31–32 — fechou.
4. Ripa de *D. giganteus*, compressão paralela com/sem nó: 70,3/63,4 MPa, Pereira, p. 104 — fechou.
5. Ripa de *D. giganteus*, tração paralela sem nó: 245,4 MPa, Pereira, p. 104 — fechou.
6. *P. aurea*, flambagem CP-2 de 1800 mm: 20,097 kN medidos e 19,19 kN Euler, Sánchez Cruz, pp. 98–102 — fechou.
7. *P. aurea*, CP-1 do mesmo comprimento: 16,022 kN medidos e 10,75 kN por Southwell, Sánchez Cruz, p. 104 — fechou.
8. *P. edulis*, diâmetros e conicidade por posição: Fritz, pp. 6, 8–9, 12 — fechou.
9. *D. asper*, maturidade anatômica de amostras de dois grupos: 60%, Cerrón-Oyague, pp. 5–6 — fechou, com amostra de dez tiras descrita na ficha.
10. *B. tulda*, densidade da seção externa à interna e tração das fibrilas: 1,47/0,652 g/cm³ e 11,3/3,89 MPa, Sarmah, pp. 4–5 — fechou.
11. Colunas LBL de *B. spinosa*, dimensões extremas: 35,04 e 4,06 kN, Manggapis, pp. 10–13 — fechou.
12. Scrimber, efeito de tamanho em compressão: 91,7 para 67,4 MPa, Goonewardena, pp. 9–11 — fechou.
13. Haste afunilada, erro do primeiro modo: 55,30%, Fabiani, Tabela 4 p. 6 e p. 10 — fechou.
14. *B. spinosa*, flexão perpendicular, nó/entrenó: razão 2,64; 32,7/12,1 MPa em tração, Hindman, p. 6 — fechou.
15. Quatro espécies verdes, compressão e faixa de umidade: Thakur, pp. 5, 8–10 — fechou.
16. *D. asper* e duas variedades de Guadua, MOE/MOR na base e máximo de MOE: Rivera-Segura, p. 6 — fechou.
17. *P. aurea*, módulo axial com e sem modelo de mola rotacional: 16,6/18,0 e 26,9/28,3 GPa, Seixas, p. 10 — fechou.
18. *O. fimbriata*, compressão/flexão e módulos: 53,5/115,9 MPa; Inzunza-Aragón, pp. 6–7 — fechou.
19. *D. giganteus*, tração após calor: 247,6 MPa a 25 °C; 190,6 MPa a 150 °C/24 h; 198,0 MPa a 175 °C/3 h, Azadeh, pp. 181–183 — valores fecham, percentuais não fecham com a base sugerida pelo texto.
20. *P. pubescens*, torção com e sem fissura: 445–800 e 158/198 kN·mm; Kravtsova, pp. 83–90 — fechou.
21. Segmentos de bambu e aço, amortecimento: 1,518%, 1,322%, 0,989%, 0,332%; Rosa, p. 70 — fechou.
22. Tiras para aderência bambu–concreto, tratamentos de superfície: 3,12–7,19 MPa, Navarro, p. 51 — fechou.
23. Taliscas com bórax quente/frio: 1,72 ± 0,35 e 1,83 ± 0,28 MPa, Sasahara, PDF pp. 53–57 — fechou.
24. Vigas de concreto com bambu/aço: 12–14,5 t e 14–15 t; Widayanto, pp. 14–15 — fechou.
25. Colunas de concreto sob ciclo lateral, bambu/controlos: 13,85–15,16 kN e deriva média 5,09%; Muhtar, pp. 6–11 — fechou.
26. Placas de fundação, bambu/aço: 96,30/93,35 kN; Muhtar, pp. 3–5 — fechou.
27. *D. asper* densificado, MOR com/sem casca: 311,80/241,30 MPa; inchamento e ciclos de estabilização, Sá, pp. 48–49, 59, 66–67 — fechou.
28. Densificação após pré-tratamento alcalino, tensão de prensa e MOR: Godoy Júnior, pp. 73–75 — fechou.
29. Vigas de duas/três ripas coladas: 87,39/53,17 MPa, Siqueira, tese p. 136; PDF p. 163 — fechou.
30. Rendimento de colmo em ripas e resíduo: 31,34%, Drumond-Wiedman, fólio 445 — fechou.
31. Vigas GLB de *B. spinosa*, flexão em duas seções: 146,78/130,66 MPa, Kumar, pp. 5–8 — fechou.
32. *B. nutans* scrimber, pressão, densidade e MOR: 21,0–31,5 kg/cm²; 0,78–1,00 g/cm³; 49,19–113,15 N/mm², Dhyani, pp. 4–5 — fechou.
33. Painéis de lâminas paralelas/perpendiculares, MOR e MOE: 239,24 MPa/25.032 MPa contra 107,31–131,97 MPa/2,2–3,4 GPa, Tarverdi, p. 88 — fechou, com divergência interna adicional registrada pelo próprio texto na linha 203.
34. Modelo sísmico PUMA, deriva e limite: 7,6‰ e 7‰, fonte p. 110 (PDF p. 12) — valor fecha; jurisdição e página citadas no texto não fecham.

## Contagem por tipo
SUJEITO 1 · VALOR 1 · INVERSAO 1 · PAGINA 1 · COBERTURA 2 · OMISSAO 1 · FATO 1 · DIDATICA 1 · BASTIDOR 1 · ESTILO 1

## O_QUE_ESTA_RODADA_NAO_PROVA
- Não verifica as obras externas não custodiadas além do que as fichas registram sobre resumos lidos.
- Não reaudita integralmente todas as 102 referências; a amostra numérica acima cobre 34 grupos distribuídos pela Parte I.
- Não atesta segurança de projeto nem substitui ensaios ou conferência normativa independente.

## PAGINAS_LIDAS da peça
31 de 31 seções de segundo nível: Parte I — “O número não é do bambu…”, “O colmo: um tubo que já chega pronto”, “O nó: o anel que decide dois resultados opostos”, “O que o calor faz…”, “O colmo sob torção…”, “O dinamismo…”, “Aderência…”, “O que acontece quando a árvore vira tábua”, “A lâmina decide mais que a espécie”, “Por que o colmo não é a lâmina…”, “O que a norma permite calcular”, “O gargalo: a conexão”, “O que o compósito promete…”, “A indústria que existe…”, “O que a obra construída revela…”, “O desempenho sísmico…”, “Revisões e trabalhos de borda”, “O que estas obras juntas revelam”, “O que fazer com isso”, “O que a busca externa encontrou…”; Parte II — A a I; Parte III — “Referências” e “Lacunas de referência declaradas”.