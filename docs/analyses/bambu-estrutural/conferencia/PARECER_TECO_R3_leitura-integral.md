---
tipo_documental: laudo-ou-certificado-de-ensaio
titulo: "Parecer Teco R3/R3B — leitura integral das 19 fichas FIEL e reescrita das 15 derrubadas"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
alvo_auditado: "bd28017841302dd4a0c7b9194c0096945cb5337c"
auditor: "Teco (codex exec, gpt-6-luna, esforço high) em rodada única e depois em seis frentes paralelas"
veredito: NAO_APTO
data_auditoria: 2026-11-30
responsavel_curadoria: Fabio Takwara
fonte_primaria: "58 originais custodiados; 19 fichas FIEL auditadas com leitura integral; 15 reescritas a partir do original"
---
# Rodada 3 — a leitura completa, e o que ela derrubou

Ordem do soberano, literal: **"Eu quero fichas robustas. Eu quero a leitura completa do material. Não resumos."**

## 3A — a rodada única falhou, e declarou

Um agente só não cabe 1.163 páginas. O auditor leu **1 ficha de 19** e escreveu `paginas_lidas=parcial (0/106)`
nas outras 18, sem atribuir veredito ao que não leu. Isso é honestidade de instrumento, não auditoria.

## 3B — seis frentes, 1.156 páginas lidas

| grupo | fichas | páginas |
|---|---|---|
| G1 | 42 (p. 1–190) | 190 |
| G2 | 42 (p. 191–375) | 185 |
| G3 | 21, 25, 55 | 186 |
| G4 | 49, 19, 15, 34 | 182 |
| G5 | 39, 07 | 216 |
| G6 | 48, 52, 33, 22, 43, 27, 06, 31, 35 | 197 |

**Resultado: 4 mantidas, 15 derrubadas.**

```
FIEL MANTIDO ..... 06, 21, 22, 25
FIEL DERRUBADO ... 42, 49, 55, 19, 34, 27, 43, 39, 07, 35, 31, 33, 48, 52, 15
```

## O padrão que a leitura integral expôs

**Ficha-resumo certificada como leitura.** O quinto teste — cobertura — mediu o que os quatro primeiros não
viam:

```
42 Lima 2019 ....... 143.657 palavras · ficha 741 · 0 citação de página
49 Silveira 2015 ..... 40.947 palavras · ficha 419 · 1 citação
39 Reghin 2018 ....... 27.547 palavras · ficha 455 · 0 citação
48 Laroque 2022 ...... 16.234 palavras · ficha 365 · 0 citação
52 Martins 2017 ........ 8.610 palavras · ficha 347 · 0 citação
55 Pimentel ........... 2.503 palavras · ficha 362 · 0 citação
```

Resumir 375 páginas em 741 palavras e chamar isso de conferência é o defeito mais caro deste ciclo, e a
responsabilidade é de quem certificou — não destas obras.

## As 15 derrubadas, com o achado de cada uma

```
42  COBERTURA + OMISSÃO (PNMCB "pouca ou nenhuma influência"; invasoras exóticas difundidas)
49  COBERTURA + OMISSÃO (só 0,05 e 0,09 diferiram da testemunha; 0,03 foi equivalente) + fonte que
    contradiz o próprio resumo
55  OMISSÃO (colza 110–200 °C, ~140 °C, ~10 min; segundo banho de linhaça) + COBERTURA
19  ELO (ficha diz "malha e turbulência declaradas"; o artigo assume apenas "corrente de ar quente")
34  VALOR ×2 (10 colmos no total × 10 por região = 30; faixa 12–70% era da etapa exploratória,
    a final é 5–35%) — a fonte diverge de si mesma
27  OMISSÃO ("only when bamboo is already present in the cleared area or its immediate vicinity")
43  OMISSÃO (deriva 7,6/1000 excede o limite de 7/1000 do concreto armado)
39  COBERTURA (182 formulários, 36,33% dos arquitetos; ficha sem uma página)
07  INVERSÃO ("benefício energético quantificado" para o que a fonte mede como tensão: 17 → 6,95 MPa)
35  OMISSÃO (condicionamento 65±3% UR) + COBERTURA (EMC −46,7% a 180 °C/30 min)
31  OMISSÃO (recondicionamento 24 h) + COBERTURA (flexão e MOE máximos a 170 °C)
33  COBERTURA (100 t ha⁻¹ ano⁻¹ com a ressalva de origens distintas)
48  OMISSÃO (T3 imersão elevou a dureza das amostras atacadas) + COBERTURA
52  OMISSÃO ("nenhum teste não paramétrico mostrou-se eficiente") + COBERTURA
15  VALOR (Tabela 1: folha 12,5 mg/ml contra S. pneumoniae, escondido pela faixa "1,55 a 6,25")
```

**Verificação independente do parecer:** 18 das afirmações do auditor foram conferidas por busca literal no
PDF, com o resultado transcrito. 17 confirmadas na primeira tentativa; a 18ª (scrimber, 170 °C) confirmada
depois de corrigir o caractere de controle na extração.

## Reescrita — o que mudou nos números

| | antes | depois |
|---|---|---|
| palavras nas 58 fichas | 75.035 | **108.960** |
| citações de página | 699 | **1.904** |
| achados materiais | 16 | **38** |
| fichas `FIEL` | 19 | **4** |
| fichas `DIVERGE` | 10 | **25** |

As 15 fichas foram reescritas **a partir do original**, não da ficha anterior, com páginas no formato
`(p. fólio; PDF p. n)`, condições de ensaio com n e corpo de prova, e seção "o que esta obra não autoriza
concluir". Nenhuma delas foi escrita dentro do repositório antes de conferida: hash do frontmatter conferido
campo a campo, YAML sem chave duplicada, `validate` com 0 erros.

## Taxonomia estendida — o instrumento antigo não sabia nomear o defeito

A escala anterior (`SUJEITO`, `VALOR`, `NEGATIVA_INDEVIDA`, `PAGINA`) descreve ficha que **afirma errado**.
Não descreve ficha que **cala o que a fonte diz**. Entraram, com definição publicada:

- `OMISSAO` — a fonte diz, a ficha não traz, e isso muda a leitura.
- `COBERTURA` — a ficha não cobre a obra: é resumo, não leitura.
- `INVERSAO` — a conclusão do autor trocada por outra.
- `ELO` — a página citada não contém o que a ficha diz que contém.

## O que continua aberto

1. **Q4/R1** — as fichas `03`, `10`, `40`, `44` e `50` seguem com afirmações erradas apontadas e não
   corrigidas (não são `FIEL`; ficaram para o próximo ciclo).
2. **`keminski-2016` segue sem fonte** — não localizado no ambiente; declarado, não inventado.
3. **Ficha 21** — 173 de 180 páginas lidas; as 7 restantes são páginas de imagem sem camada de texto.
4. **Ficha 06/22/25** — mantidas, mas 22 e 25 têm `elo=nao_medido` por falta de numeração de página na fonte
   em alguns trechos.

## Defeito do pedido, contra mim

Mandei priorizar cinco fichas `FIEL` que não eram `FIEL` (eram `FIEL_COM_RESSALVA` e `DIVERGE`); e a soma de
páginas que publiquei na 3A estava errada (1.183 em vez de 1.163). Dois números meus, corrigidos aqui.
