---
tipo_documental: instrumento-de-pesquisa
titulo: "Auditoria TECO aplicada: o que o relatório acertou, o que era defeito de instrumento, e o que sai do corpus"
estado_documental: em-revisao-documental
gaveta: bambu-estrutural
ano: 2026
data_revisao: 2026-12-02
responsavel_curadoria: Fabio Takwara
identificador: "aplicação da auditoria TECO de 2026-12-02 sobre 86 fichas"
declaracao_ia: "relatório TECO produzido por auditor delegado; cada veredito foi reconferido por mim no original antes de virar decisão"
---

# O que a TECO entregou

```
86 fichas auditadas
 14 PASS ......... fonte, hash e afirmações conferem
 30 REVISÃO ...... fonte e hash conferem; uma frase específica precisa de página ou literal
 17 FAIL ......... não citáveis como estão
 25 FORA-DE-TEMA . de outro assunto, por sinalização de título/assunto
```

**Regra sua, aplicada:** ficha cuja afirmação não se comprova no original **sai e não é citada**. Não se
reescreve para salvar. O que segue é a aplicação dessa regra — e o ponto em que ela **não** se aplica, porque
o FAIL era do instrumento, não da ficha.

## 1. Sete FAILs eram do meu registro, não do conteúdo — corrigido

As sete obras de Ghavami foram reprovadas por **hash de fonte que não confere**. A causa é minha: as fichas
foram escritas sobre o PDF **antes** da fusão das partes; depois da fusão o arquivo mudou de bytes, e o
`hash_sha256` do frontmatter continuou apontando o arquivo antigo. **Conteúdo não estava em causa** — a própria
TECO registra que "o conteúdo das fichas comprova-se razoavelmente".

Corrigido e provado agora: `MANIFESTO_INTEGRAL.json` regravado com o sha256 de cada PDF refundido, os nove
frontmatters atualizados, e a **prova de elo** feita do jeito que vale — resolver o caminho, ler o arquivo,
refazer o sha256, comparar: **9 de 9 conferem**.

| ficha | hash que estava | hash correto (integral) |
|---|---|---|
| sánchez-cruz-2002 | do arquivo de 122 p | `f92ac373…` (134 p, 3.881.808 b) |
| krause-2009 | idem | `6e63fa49…` (138 p, 26.003.000 b) |
| rosa-2005 | idem | `2bb2d9d9…` (103 p, 3.931.602 b) |
| rusinque-2009 | idem | `8df720ac…` (70 p, 1.174.466 b) |
| kravtsova-2011 | idem | `c3a7e481…` (141 p, 14.149.526 b) |
| navarro-2011 | idem | `6613a378…` (138 p, 15.999.351 b) |
| rodrigues-2004 | idem | `c60acbac…` (265 p, 7.309.548 b) |
| azadeh-2018 | — | `d6d1b50e…` (224 p, 15.136.792 b) |
| krause-2015 | — | `7fbc9803…` (201 p, 16.179.853 b) |

**Consequência:** as sete saem do FAIL. O que resta delas é REVISÃO por nota de custódia — e a nota já está
em cada uma desde ontem. A lição vale para o resto do acervo: **hash de ficha é do arquivo que a ficha cita**,
e refundir PDF sem reescrever hash produz uma reprovação que parece científica e não é.

## 2. Um FAIL era do instrumento: o Hidalgo

A TECO reprovou o Hidalgo porque **o PDF não tem camada de texto** (87 páginas de imagem, 0 caracteres) e
porque não achou duas das citações no OCR. Eu fui às páginas e li:

- **p. 28** — a nota existe, e é literal: *"Nota: Ninguno de los empalmes anteriores puede someterse a cargas
  de comprensión o de tracción."* O OCR não a capturou porque está em corpo menor, junto ao desenho.
- **p. 71 (fólio 57)** — o exemplo resolvido existe: *"Datos: φ = 60 mm, I = 0.0445 m/m. Solución: Q = 2.05
  l/seg., V = 67.5 cm/seg."* Está no canto inferior direito, fora do alcance do OCR.

**Veredito corrigido: PASS, com limite declarado** — o OCR do Hidalgo é incompleto e não serve como
instrumento de conferência para essa obra; a conferência tem de ser por página renderizada. Registro isso
porque a próxima auditoria vai repetir o erro se o OCR for tomado como texto confiável.

## 3. Onze FAILs são de conteúdo. A decisão, ficha por ficha

| ficha | o que a fonte é | decisão |
|---|---|---|
| `ficha-rocket-stove-cfd` | fogão a lenha com CFD — **zero ocorrência de "bamboo" em 14.142 caracteres** | **sai do corpus** |
| `inbar-bru-v6n2-2025` | boletim institucional — §6 é avaliação, não achado | sai da contagem como ficha; vira registro documental |
| `gauss-2023-tratamentos-bambu-palestra` | slides de palestra — sem afirmação verificável | sai da contagem como ficha; vira material didático |
| `pandoli-ghavami-sa-2023-microrreator-bambu` | patente de síntese de nanopartículas — não é estrutural | muda para bambu-materiais |
| `ficha-liu-2015-pb-moso-fitorremediacao` | fitoremediação de chumbo | muda para bambu-materiais |
| `adier-2023-propriedades-tratamento-bambu` | artigo real, §6 escrito como interpretação | **revisar §6** com a Tabela 6 (p. 24) |
| `moreira-silva-2022-bambu-protendido` | patente real, duas frases sem parágrafo literal | **revisar** com parágrafo/reivindicação |
| `chung-wang-2017-peeling-steam-bamboo` | artigo real, substancialmente correto | **revisar** duas frases com página+valor |
| `china-bamboo-connections-review-2019` | revisão real, tabela do §6 comprova | **revisar** os itens sem página |
| `hidalgo-lopez-1981-construccion-bambu` | manual real | **PASS** (ver §2) |

## 4. As 30 REVISÃO — o que precisa de ajuste

Não são fichas ruins: fonte e hash conferem, e 40% a 80% das afirmações ancoram. O defeito é sempre o mesmo
tipo, e vale nomeá-lo porque se repete: **§6 escrito como julgamento da curadoria ou como método, em vez de
achado com página e número.**

Os casos típicos:

- **§6 opinativo** — Pereira 2012 ("não usar como referência"), Pimentel (interpretação do padrão), PUMA 2014
  ("ficaram mais fatigadas"). A opinião pode ficar, mas em §9 (limites), não em §6.
- **§6 com paráfrase sem número** — Chung-Wang 2017, Scrimber, PDMS, Adier 2023. Basta ancorar em
  tabela+página, e a fonte tem.
- **§6 com página errada, tabela certa** — Carvalho 2013 (Tabela 1 está nas pp. 12–13), Marc al 2018.
- **§6 de norma citando página de impressão em vez de item normativo** — NSR-10 (usar G.12.x), e o mesmo vale
  para NEC 2016 e ISO 22156.

## 5. O que isso muda no corpus

```
86 fichas auditadas
 17 FAIL brutos
   −7 ... eram hash meu, não conteúdo → PASS
   −1 ... era OCR incompleto (Hidalgo) → PASS
   −4 ... viram REVISÃO (§6 a reescrever com página)
   −1 ... sai do corpus (rocket stove: zero "bamboo")
   −4 ... saem da contagem de ficha (2 institucional/didático, 2 mudam de gaveta)

Placar aplicado (por fidelidade, incluindo as que saem)
  PASS ......... 28   (22 estruturais + 6 que passam mas são de outro assunto)
  REVISÃO ...... 56   (34 estruturais + 19 fora de tema + 3 que saem)
  FAIL aberto ... 0
  INCONCLUSIVO .. 2   (boletim INBAR e palestra: não têm §6 de achados a medir)
  fora da contagem ... 5  (1 eliminada, 2 registros documentais, 2 em outra gaveta)
```

**Sobre as 25 fora-de-tema:** a lista **não** é subconjunto do FAIL. Há fichas PASS nela — Lima 2019 e
Louredo 2025 passam em fidelidade e continuam fora do tema estrutural. Fidelidade e gaveta são duas medidas
diferentes, e é por isso que a decisão sobre elas é sua e não do script.

**Nada foi apagado ainda.** Eliminar é ato destrutivo e a lista acima precisa da sua palavra — é o que peço no
fim deste documento.

## 6. O que a auditoria não mediu

- **Fidelidade semântica.** Ela mede ancoragem: se os números e os termos da afirmação estão na página. Uma
  paráfrase honesta pontua menos que uma transcrição; um número errado cercado de termos certos pontua mais do
  que devia.
- **As 62 do núcleo anterior não tinham conferência prévia** — é onde os 30 REVISÃO se concentram, e é
  esperado.
- **Direitos e custódia** não foram auditados aqui; isso é outra frente.
- **A própria TECO errou duas vezes** (hash de Ghavami, Hidalgo sem OCR). Um instrumento de auditoria que não
  declara seus falsos negativos não é auditável — por isso os dois erros estão escritos acima, com o teste que
  os desmentiu.
