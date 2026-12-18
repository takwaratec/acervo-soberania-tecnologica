---
schema: ACERVO_REGISTRO_DE_CUSTODIA
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Custódia — emenda 3 da frente bambu-tratamento: as duas diretivas europeias que estavam pendentes de upload"
gaveta: bambu-tratamento
frente: BAMBU-TRATAMENTO
ano: 2026
data_revisao: 2026-12-18
responsavel_curadoria: Fabio F. Resck
declaracao_ia: "registro do upload executado e das medições de hash do provedor"
---

# Custódia — emenda 3: as duas diretivas europeias saem da pendência

O acatamento do parecer Sol (v12) e o pacote v13 registraram, nomeados, dois objetos custodiados
localmente com SHA-256 e não enviados ao Drive por `invalid_grant`: a **Diretiva 2004/42/CE**
(PDF, 143.716 bytes) e a **Diretiva 2008/79/CE** (HTML, 24.340 bytes). Com a credencial do
`gdrive-pessoal-rw` reconectada pelo titular, os dois subiram em 18/12/2026, na pasta da frente,
sob os prefixos seguintes da numeração do lote.

## Destino e nomes

```
gdrive-pessoal-rw:TakwaraTec_Acervo/00_CUSTODIA_R4/tratamentos-bambu/
```

| Nome no Drive | Bytes | SHA-256 | drive_id |
|---|---:|---|---|
| `2043_diretiva-2004-42-ce-doue-l143-2004.pdf` | 143.716 | `b1710937fe87de9ba944f9384b3367ab984a24d814fe300c22521c0d75249e04` | `10ZTEwi5PRr0Eoo4KbufMDXTOwsNSBe2t` |
| `2044_diretiva-2008-79-ce-boe.html` | 24.340 | `fedd80a114b8d403ebccccd457c630c9f499b0bd02d8d67e5debaa9851b82cf2` | `1MKhfYm2uMCoiw3YQaLeeApHuU4dgnKU8` |

Fonte local (durável): `_privado/governanca-operacional/custodia-web/20261214-sol-v12-correcoes/`,
com `MANIFESTO_SHA256.txt` conferido (`shasum -c`: os dois OK) antes do envio.

## Medição

- `rclone copy --checksum` (sem `sync`) a partir do staging; sonda de escrita apagada antes;
- `rclone hashsum SHA256` do provedor igual ao sha256 local nos dois objetos (2/2);
- reabertura: o 2043 foi baixado de volta e o sha256 conferiu;
- contagem por `rclone size`: **77 objetos / 165.385.478 bytes** antes; **79 / 165.553.534** depois dos
  dois objetos; **80 / 165.555.020** com o manifesto de emenda.

Manifesto da emenda, gravado na mesma pasta: `MANIFESTO_EMENDA_3_20261218.json` (1.486 bytes,
sha256 `b9636b6f7fae9ab37f5fb1fd93ecfebc0a11d8168bc7d7b74dd508cbc75e2940`), sem tocar `MANIFESTO.json`
nem as emendas 1 e 2.

**Não se reescreve o histórico:** o acatamento v12 e os pacotes v13 e v14 continuam dizendo que o
upload estava pendente na data deles — era verdade. Este registro só fecha a pendência.
