---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Parecer Teco — versão 7 do estado da arte estrutural (rodada 10, revisão de citações e unidades, esforço high)"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
auditor: "Teco (codex exec, gpt-6-luna, esforço high)"
data_auditoria: 2026-12-17
responsavel_curadoria: Fabio Takwara
fonte_primaria: "ESTADO_DA_ARTE_ESTRUTURAL_V7.md — documento único, 100 fichas custodiadas + 2 externas"
---

# PARECER TECO — v7 do estado da arte (rodada 10, revisão de citações e unidades)
AUDITORIA: ESTADO_DA_ARTE_ESTRUTURAL_V7.md, revisão pós-PR #378  
MODELO: gpt-6-luna (esforço high)  
DATA: 2026-12-17

## Veredito

VEREDITO: APTO_COM_RESSALVA  
A amostra numérica e as conversões didáticas fecham, mas a conversão de citações ainda atribui afirmações de Liu, Davor e Fuqaha a Kelkar e deixa resíduos que prejudicam a leitura.

## Conversão de citação (amostra)

| # | Autor (ano, p.) | Fecha? | Observação |
|---|---|---|---|
| 1 | Gutiérrez-González et al. (2014, p. 247; PDF p. 4) | Sim | Os 478 são pontos válidos após descarte, conforme a ficha. |
| 2 | Gutiérrez-González et al. (2014, p. 249; PDF p. 6) | Sim | A faixa de 11%–20%, a previsão da NSR-10 e a faixa de 12%–18,5% estão atribuídas à página indicada. |
| 3 | Sánchez Cruz (2002, p. 98–102; p. 104) | Sim | Cargas de 20,097/19,19 kN e 16,022/10,75 kN correspondem aos corpos e comparações descritos. |
| 4 | Sarmah et al. (2025, p. 4–5) | Sim | Densidade e tração de fibrila fecham; o sujeito é a fibrila isolada, não o colmo. |
| 5 | Hindman et al. (2024, p. 6) | Sim | Razão 2,64:1 e médias de tração/compressão batem; a ficha registra que 2,64 é o valor declarado pela fonte. |
| 6 | Rivera-Segura et al. (2024, p. 6) | Parcial | Valores e variedade South estão corretos, mas “South ao topo Rivera-Segura” deixa o sobrenome colado à afirmação. |
| 7 | Muhtar et al. (2024, p. 3, 5) | Parcial | As cargas fecham; “70,25 kN Muhtar” deixa o autor colado à unidade e ao número anterior. |
| 8 | Scharfenberg et al. (2024, p. 7) | Sim | A divergência entre tabela e conclusão sobre resistência ao choque é atribuída à fonte. |
| 9 | Liu et al. (2025, p. 1, 5–10) | Não | A afirmação sobre a revisão de Liu termina com páginas de Kelkar (2023); a ficha de Liu confirma Scopus, 59 artigos e 17 fatores. |
| 10 | Davor et al. (2026, p. 6) | Não | As 13 entradas da tabela de Davor são citadas como Kelkar (2023, p. 2, 6). |
| 11 | Fuqaha et al. (2025, p. 4–5) | Não | Os 12 compósitos e as notas de três especialistas são citados como Kelkar (2023, p. 4–8). |
| 12 | Rosa (2005, p. ?) | Não | Em “Rosa 2005”, seção 306, faltam parênteses e página; a afirmação trata da medição de rigidez dinâmica. |

## Achados (novos)

### J01 — Três afirmações da seção de revisões atribuídas à obra errada

- Gravidade: maior
- Tipo: ATRIBUICAO
- Onde: seção “Revisões e trabalhos de borda”, linha 312.
- O texto diz: Liu (2025) seleciona 59 artigos e chega a 17 fatores; Davor (2026) consolida 13 entradas; Fuqaha (2025) ordena 12 compósitos com notas de três especialistas. Cada afirmação termina com referência a Kelkar (2023).
- A ficha diz: a ficha de Liu confirma 59 artigos e 17 fatores; a de Davor confirma 13 entradas na Tabela 2; a de Fuqaha confirma 12 compósitos e julgamentos linguísticos de três especialistas.
- A fonte diz: os dados e páginas dessas afirmações pertencem, respectivamente, a Liu, Davor e Fuqaha — não a Kelkar.
- Por que é defeito: a citação leva o leitor à obra errada para conferir três afirmações centrais do parágrafo. É um erro de atribuição, não apenas de pontuação.
- Correção proposta: substituir as três referências a Kelkar pelas páginas correspondentes das fichas e obras citadas: Liu (2025, p. 1, 5, 8, 14); Davor (2026, p. 6); Fuqaha (2025, p. 4–5).

### J02 — Resíduos da conversão deixam autores colados e aspas sem par

- Gravidade: menor
- Tipo: ESTILO
- Onde: linhas 37, 75, 139, 149, 155, 284, 288 e 306.
- O texto diz: há trechos como “... fibras Gutiérrez-González et al.”, “South ao topo Rivera-Segura”, “70,25 kN Muhtar”, além de aspas soltas antes de “Sá”, “Godoy Júnior” e “Bussinger”. A citação de Rosa na linha 306 aparece como “Rosa 2005”.
- A ficha diz: as atribuições de Gutiérrez-González, Rivera-Segura, Muhtar, Sá, Godoy Júnior e Bussinger são identificáveis e, na amostra conferida, os autores estão corretos; o problema é a forma em que foram encaixadas.
- A fonte diz: —.
- Por que é defeito: o nome do autor parece continuar a afirmação ou a unidade anterior; as aspas deslocadas parecem abrir uma citação direta, embora não haja trecho citado.
- Correção proposta: isolar citações parentéticas após a afirmação, fechar a pontuação e remover aspas residuais. Para Rosa, acrescentar a página da ficha que sustenta essa frase.

### J03 — A unidade kN/mm e a distinção entre tensão e resistência ainda precisam de precisão

- Gravidade: menor
- Tipo: DIDATICA
- Onde: linhas 32–33, 240 e verbete “Tensão”, linhas 413–414.
- O texto diz: define tensão como força por área e ilustra que “70 MPa” significa que cada milímetro quadrado “aguenta 70 newtons”; a tabela usa kN/mm sem explicar essa unidade.
- A ficha diz: —.
- A fonte diz: —.
- Por que é defeito: tensão descreve força por área; resistência é um limite medido para um material ou elemento sob condições determinadas. Já kN/mm expressa rigidez por deslocamento, grandeza usada na tabela sem definição didática.
- Correção proposta: distinguir tensão solicitante de resistência do material no parágrafo introdutório e definir kN/mm como carga por unidade de deslocamento, sem apresentá-la como resistência.

## Amostra numérica

Conferi 20 grupos numéricos nas fichas correspondentes; também cotejei valores disponíveis nos textos em `material/fontes_advances/`. Não encontrei divergência numérica na amostra.

| Seção | Conferidas | Fecharam | Não fecharam |
|---|---:|---:|---:|
| Norma e umidade: Marçal; Gutiérrez-González; faixa NSR-10 | 3 | 3 | 0 |
| Colmo, flambagem e anatomia: Pereira; Sánchez Cruz; Rusinque; Fritz; Sarmah | 5 | 5 | 0 |
| Nó, espécie e propriedades: Hindman; Rivera-Segura; Seixas; Azadeh | 4 | 4 | 0 |
| Aderência e elemento de concreto: Navarro; Widayanto; Muhtar (2024) | 3 | 3 | 0 |
| Produtos e processo: Sá (2022); Godoy Júnior; Harries; Napolitano; Tarverdi | 5 | 5 | 0 |
| **Total** | **20** | **20** | **0** |

## Contagem por tipo

ATRIBUICAO 1 · ESTILO 1 · DIDATICA 1

## O_QUE_ESTA_RODADA_NAO_PROVA

- A amostra de 20 grupos não equivale à rechecagem de cada número das 100 fichas custodiadas.
- As conferências de página citadas neste parecer não validam cada página de cada referência da bibliografia.
- O cotejo de unidades confirma as aproximações centrais examinadas: 1 MPa ≈ 10,2 kgf/cm²; 159 MPa ≈ 1,6 t de força/cm²; 46,8 MPa ≈ 0,5 t de força/cm². Não confirma o uso dessas aproximações em todas as passagens do documento.

## PAGINAS_LIDAS da peça

31 de 31 seções de segundo nível: Parte I (20 seções, da abertura “O número não é do bambu” a “O que a busca externa encontrou fora do corpus”); Parte II (glossário A–I); Parte III (“Referências” e “Lacunas de referência declaradas”).