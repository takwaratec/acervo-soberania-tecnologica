---
schema: ACERVO_INSTRUMENTO_AUDITORIA_R1
titulo: "Instrumento de auditoria externa — visão autoral (Anais da pesquisa, 2018–2024)"
gaveta: visao-do-autor
frente: MTCC-MEMORIA-AUTORAL
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
manifest_id: VISAO-DO-AUTOR-AUDITORIA-EXTERNA-20261219-R1
auditor_destinatario: GPT-Sol (auditor externo)
responsavel: Fabio F. Resck
responsavel_curadoria: Fabio F. Resck
assistencia_documental: agente de IA, sujeito a revisao humana
data_revisao: 2026-12-19
---

# Instrumento de auditoria externa — visão autoral

**Para:** auditor externo (Sol), com acesso ao repositório e à pasta de custódia no Drive.
**Objeto:** a camada pública da frente MTCC-MEMORIA-AUTORAL no commit `70a563da` — 33 arquivos (`docs/analyses/visao-do-autor/**`), 867.956 bytes.

## 1. O que se pede

Quatro perguntas, e as quatro podem dar negativo:

1. **A custódia confere?** Os 33 arquivos do commit `70a563da` estão no Drive em `memoria-autoral-20261205/visao-do-autor/`, com o mesmo byte? O manifesto de custódia é `MANIFESTO_EMENDA_1_VISAO_DO_AUTOR_20261218.json` (sha256 `bc9918e0…`), 33/33 medidos pelo provedor.
2. **O estado da arte sustenta o que afirma?** `estado-da-arte-anais-da-pesquisa.md` declara 58 unidades lidas com `24 LIDO_INTEGRAL · 17 LIDO_PARCIAL · 12 NAO_OBTIDO · 4 NAO_LIDO · 1 NAO_VERIFICAVEL`. Cada afirmação remete a uma unidade (`Uxx`). Confira uma amostra: a página citada contém o que o texto diz?
3. **A régua é a mesma das outras gavetas?** Front matter, citação autor–ano com página quando há leitura, bibliografia ao fim. A peça irmã de leitura, `leitura-anais-pesquisa-2018-2024.md` (v3), é relato em primeira pessoa — verifique se a fronteira entre **relato do autor** e **estado da arte do corpus** está mantida e declarada.
4. **O material sustenta o passo seguinte?** Estes documentos podem ir a um artigo/edição com DOI, ou só a uma versão revisada? Sim, não, ou sim com condições listadas.

"**Aprovado com ressalvas**" é resposta aceitável. "Parece bom" não é.

## 2. Onde está o material

| artefato | caminho | o que prova |
|---|---|---|
| Manifesto do pacote | `docs/analyses/visao-do-autor/auditoria_sol_r1/MANIFESTO_AUDITORIA_SOL_VISAO_DO_AUTOR_R1.json` | os 33 arquivos com `sha256` e bytes, medidos no commit `70a563da` |
| Mapa de custódia | `docs/analyses/visao-do-autor/auditoria_sol_r1/MAPA_DE_CUSTODIA_VISAO_DO_AUTOR_R1.md` | tabela derivada do manifesto: arquivo · bytes · sha256 · caminho no Drive |
| Estado da arte | `docs/analyses/visao-do-autor/estado-da-arte-anais-da-pesquisa.md` | o objeto principal |
| Leitura (relato) | `docs/analyses/visao-do-autor/leitura-anais-pesquisa-2018-2024.md` (v3) | apresentação em primeira pessoa |
| Anais (síntese) | `docs/analyses/visao-do-autor/anais-da-pesquisa-2018-2024.md` | a síntese curatorial de 2018–2024 |
| Fichas da memória | `docs/analyses/visao-do-autor/memoria-autoral/00…06` + 2 JSON | inventário, corpus, estados epistêmicos, reaproveitamento |
| Cadernos 01–07 (pt/en) | `docs/analyses/visao-do-autor/caderno-*.md` | a série autoral depositada no Zenodo |
| Peças HTML | `LEITURA_anais-pesquisa-2018-2024.html`, `PREVIA_estado-da-arte-anais-da-pesquisa.html` | derivadas por `gerar_leitura_anais.py` e `gerar_previa_anais.py` |
| Registro de custódia | `docs/analyses/visao-do-autor/CUSTODIA_EMENDA_1_20261218.md` | o envio de 18/12 e a remedição do pacote de 5/12 |

## 3. Ordem de leitura

1. este instrumento
2. `MANIFESTO_AUDITORIA_SOL_VISAO_DO_AUTOR_R1.json`
3. `MAPA_DE_CUSTODIA_VISAO_DO_AUTOR_R1.md`
4. `estado-da-arte-anais-da-pesquisa.md`
5. `leitura-anais-pesquisa-2018-2024.md`
6. `memoria-autoral/04-estados-epistemicos-20261210.md` e `ESTADOS_EPISTEMICOS.json`
7. os cadernos, na ordem 01→07 (só se for conferir citação)

## 4. O que conferir, e onde está

- **Hash de arquivo:** `sha256` do manifesto contra `git show 70a563da:<arquivo>` e contra o arquivo no Drive.
- **Número de unidades e estados de acesso:** o front matter de `estado-da-arte-anais-da-pesquisa.md` (`unidades_lidas: 58`, `estados_de_acesso`).
- **Citação:** o corpo cita por autor–ano e remete a `Uxx`; a bibliografia deve listar as obras na mesma ordem de aparição.
- **Custódia:** 33 arquivos na pasta do Drive, contados por `rclone lsjson`; nenhum deles é binário de terceiro (o objeto é documentação autoral).

## 5. Defeitos conhecidos e limites declarados

- **12 `NAO_OBTIDO`, 4 `NAO_LIDO`, 1 `NAO_VERIFICAVEL`** no estado da arte: estão declarados no front matter, e o texto diz o que isso impede afirmar.
- **A custódia privada** (`_privado/governanca-operacional/memoria-autoral/**`) **não** viaja neste pacote; fica no pacote de 5/12. O auditor não a recebe.
- **O pacote de 5/12 tinha uma discrepância de manifesto** (842 `arquivos` vs 843 em `pastas`; 6 objetos fora de `arquivos`): está registrada em `CUSTODIA_EMENDA_1_20261218.md` e **não** foi corrigida no manifesto original.
- **Não há ancoragem por página** para este objeto: a régua de unidades ancoradas das gavetas de revisão não foi aplicada aqui; a unidade é o `Uxx` do arquivo de estados epistêmicos.
- **Os HTMLs** são derivados; se divergirem do `.md`, o `.md` é a verdade.

## 6. O que não deve esperar encontrar

- PDF de terceiro não está no repositório (direito autoral): o que se publica é o manifesto com `sha256`.
- Laudo, resultado de ensaio ou prova técnica: este objeto é **visão autoral**, não revisão sistemática.
- Parecer anterior: o par de auditoria desta frente começa nesta rodada.

## 7. Como reproduzir

```bash
git clone --branch main https://github.com/takwaratec/acervo-soberania-tecnologica.git
cd acervo-soberania-tecnologica
git rev-parse 70a563da        # 70a563dabd61a66ff69dfb6cfaaef0c1abd43016
python3 - <<'EOF'
import json,hashlib,subprocess
m=json.load(open('docs/analyses/visao-do-autor/auditoria_sol_r1/MANIFESTO_AUDITORIA_SOL_VISAO_DO_AUTOR_R1.json'))
ok=bad=0
for f in m['fontes']:
    b=subprocess.run(['git','show','70a563da:'+f['path']],capture_output=True).stdout
    (ok:=ok+1) if hashlib.sha256(b).hexdigest()==f['sha256'] and len(b)==f['bytes'] else (bad:=bad+1)
print('ok',ok,'bad',bad)
EOF
```

Saída esperada: `ok 33 bad 0`.

## 8. Perguntas fechadas (responda uma linha cada)

- Q1. Os 33 arquivos do manifesto existem no Drive, com bytes e sha256 iguais? `SIM`/`NAO` + quantos.
- Q2. O estado da arte afirma algo que a unidade `Uxx` citada não contém? `NAO` + amostra, ou `SIM` + a linha.
- Q3. A fronteira relato-do-autor × estado-da-arte está declarada e mantida? `SIM`/`NAO`.
- Q4. O que você tentou conferir e não conseguiu, com o motivo.
- Q5. Veredito: `APROVADO` / `APROVADO COM RESSALVAS` / `DEVOLVIDO`.
