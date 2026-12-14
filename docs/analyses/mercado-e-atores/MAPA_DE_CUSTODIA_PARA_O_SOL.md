---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Mapa de custódia e acesso para a auditoria externa do conjunto — eixo mercado e atores"
data_revisao: 2026-12-14
responsavel_curadoria: Fabio F. Resck
gaveta: mercado-e-atores
frente: MERCADO-E-ATORES
---
# MAPA DE CUSTÓDIA — MERCADO-E-ATORES

**PR:** ver o número no despacho · **Branch:** `hermes/mercado-e-atores-pacote-sol-20261214` · **Base:** `main` · **HEAD auditado:** `117c84a5` (commit de conteúdo) · **Estado da PR:** draft.

## Onde está cada coisa

- **No repositório:** o dossiê unico e as peças, em `docs/analyses/mercado-e-atores/` — o objeto é `DOSSIE_MERCADO_E_ATORES_20261214.html`, e os `.md` são o fonte conferível de cada peça.
- **No Drive, em leitura:** a pasta `mercado-e-atores-sol-20261214`, que abre por este endereço no navegador:
  https://drive.google.com/drive/folders/1pPURWePlbdHw4h1rap7jmOCclyT2WfXs
  (conferido no ato: responde 200 e lista a pasta com 12 objetos e o `MANIFESTO_CUSTODIA.json`). A pasta foi montada no remoto de custódia do acervo porque o remoto canônico está sem token até a próxima reconexão OAuth de quem o opera; o envio para o destino canônico é ato pendente, declarado aqui.

## A tabela, derivada do manifesto

| arquivo | bytes | sha256 | papel |
|---|---|---|---|
| `cnpq-chamada-25-2008-edital.txt` | 33283 | `07419beb8588a69c8312d89c69d9ce6b68738cd2d25cb65050745acc27e2932e` | edital CNPq 25/2008 (extraido do PDF) |
| `cnpq-resultado-25-2008-contemplados.txt` | 718 | `f4d2ebe451a16f5a0f6956f8a0e7fcda1bc78de89d3d17c1b145080743cc3553` | lista de resultado CNPq 25/2008 (extraida) |
| `finep-ctagro-2024-resultado.txt` | 47517 | `261003f8cdb3bbec0b63fa4aa4c5bc9034c8ab9e6760c015808b6932371e495e` | resultado de habilitacao CT-Agro 2024 (extraido) |
| `bambu-por-ncm-2020-2025.csv` | 11772 | `32ab18a470110c1f64f88871d7c5ea62f4a95b36eab76f9fe8224c8d753e98a0` | recorte Comex por NCM |
| `bambu-por-uf-2025.json` | 3061 | `5d284c2c47942e12b2b2036e43ab94601dc04278fa128af50d56a12747363d94` | recorte Comex por UF 2025 |
| `acre-edital-pesquisas-bambu-2017.html` | 156065 | `6f12c1cdce137feba7e36cb68cc86e5f898cb6d47a34dcdb9bcd1a0af8ae0d55` | pagina do edital do Acre/Fapac 2017 |
| `acre-investe-projetos-bambu.html` | 166021 | `ef9b1eaa77168d13b42508872e9d22b1c59187f5718b7c8f2d696698f88199c1` | pagina do anuncio do Acre 2017 |
| `embrapii-5mi-bambu-2020.html` | 134017 | `aa0d4ada4f863ac3dc383c4559f336c4598e159b6f39dadff66bf50e6a791e16` | anuncio Embrapii 2020 |
| `prestacao-contas-progrupos-16102020-REDIGIDA.txt` | 4393 | `390e6f39240757c9e38e099e945676841b6411501babf87183547830d744bddd` | prestacao de contas parcial, redigida |
| `relatorio-final-progrupos.pdf` | 2395279 | `a1577457a9b912d312bf113891c0124ad3f0452661885aa8cc75f1710fb21421` | relatorio final PRO-GRUPOS |
| `relatorio-final-dinailza-fabio.docx` | 379383 | `ee2d597cd11b7d0936c77f8a6ebd92feb82a97956c2c7dd89c6ab090f2fedd66` | relatorio PIBITI 2020 |
| `anexo-i-readequacao-de-custeio.docx` | 1136661 | `ce9aafc35643d1e0a0bb3dc4f43ec6c931b076d739ccd588597537673ed28209` | ANEXO I readequacao |

Agregado: 12 objetos, 4468170 bytes, em uma pasta unica no remote. Cada arquivo foi copiado para o Drive e a contagem fechou por leitura de volta da listagem (12 de 12, por nome e tamanho). Os sha256 da tabela saem de `MANIFESTO_CUSTODIA.json`, que viaja na mesma pasta.

## Como conferir

Pelo navegador, sem instalar nada: abra o link acima e compare cada arquivo com a tabela — nome, bytes e `sha256`.

Para quem usa `rclone`, o comando sobre a pasta montada, com o nome do remoto da custódia no lugar de `<remoto>`:

```
rclone lsf -R <remoto>:CustodiaAcervo/mercado-e-atores-sol-20261214
rclone hashsum sha256 <remoto>:CustodiaAcervo/mercado-e-atores-sol-20261214/pdf/<arquivo>
```

O nome do remoto é o mesmo que o acervo usa para as pastas de custódia, e a pasta tem o mesmo padrão das rodadas anteriores. Para o auditor sem conta configurada, o link do navegador é o caminho.

## O que a custódia cobre, e o que não cobre

Cobre as fontes primárias dos editais, do comércio e da prestação de contas. **Não cobre** os documentos originais com dados pessoais: a prestação de contas viaja redigida, com `[REDIGIDO]` no CPF, no endereço, no telefone e no correio eletrônico, e a versão original fica em área privada. Não cobre também os CSVs integrais do Comex, que são base pública de grande porte; o recorte por NCM e por UF é o que está aqui.

**A ausência de um arquivo nesta pasta deve ser lida como ausência de acesso, não como ausência de pesquisa.**
