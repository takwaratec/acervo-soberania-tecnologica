---
schema: ACERVO_INSTRUMENTO_PESQUISA_R1
gaveta: cupulas-geodesicas
frente: CUPULAS-GEODESICAS
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
homologacao_automatica: false
responsavel_curadoria: Fabio Takwara
assistencia_documental: agente de IA, sujeito a revisao humana
titulo: "Fichas com endereço errado no pacote herdado — P03-01 e P03-02"
data_revisao: 2026-11-30
---

# Duas fichas com endereço errado no pacote herdado

**Observação registrada por ordem do soberano (30/11/2026):** *"faça uma observação dessas duas fichas
que não pertencem a essa gaveta e que estão com o endereço errado, que são as do PU Vegetal e do
Castor Oil."*

**Registro, não conserto.** O pacote `DOM-HAB-R1` é histórico e **não se altera**: nada foi movido,
nada foi apagado, nada foi reescrito em `09_fichas/`. Esta nota é o que impede que as duas sejam
reprocessadas por engano na gaveta de cúpulas.

---

## 1. As duas fichas

| ficha no pacote | tema real | eixo a que pertence |
|---|---|---|
| `09_fichas/FICHA_P03-01_Castor_Oil_PU_Bamboo_Charcoal.md` | resina PU à base de óleo de mamona + bamboo charcoal | **`pu-vegetal`** |
| `09_fichas/FICHA_P03-02_Bamboo_Fibre_PU_Foam.md` | espuma PU reforçada com fibra de bambu | **`pu-vegetal`** |

Nenhuma das duas é cúpula geodésica. As duas estão **no pacote de habitação em cúpula**, que é o
pacote da herança `DOM-HAB-R1`, e por isso herdaram o endereço dele.

## 2. Por que o endereço está errado — e por que isso não é detalhe

O pacote `DOM-HAB-R1` é **um pacote só, com dois assuntos**. As fontes `A*` estudam a cúpula; as
fontes `P03` estudam o **poliuretano vegetal** que preenche a cavidade de parede do sistema. O
prefixo `P03` já dizia isso: é outro bloco, não outro número na mesma série.

**Consequência medida:** essas duas fichas **já estão reprocessadas e publicadas** na gaveta certa.
Conferido na `origin/main`:

| ficha no acervo público | `ficha_id` | DOI | `eixo` declarado | estado |
|---|---|---|---|---|
| `docs/analyses/pu-vegetal/chen-tai-2018-castor-oil-polyurethane-bamboo-charcoal.md` | `FICHA_P03-01_Castor_Oil_PU_Bamboo_Charcoal` | `10.3390/polym10101100` | `PU-COMP-BIO-R1` | `homologado-documentalmente` |
| `docs/analyses/pu-vegetal/mohd-radzi-ali-et-al-2026-bamboo-fibre-polyurethane-foam.md` | `FICHA_P03-02_Bamboo_Fibre_PU_Foam` | `10.15376/biores.21.3.5768-5784` | `PU-COMP-BIO-R1` | `homologado-documentalmente` |

**Ou seja: não há trabalho a fazer nelas.** Elas já foram reprocessadas pela régua do R4, com
`ficha_id`, DOI, `eixo` e nome por sobrenome de autor — na gaveta `pu-vegetal`. O que existe hoje é
**duplicata de herança**: a cópia crua em `_privado/fontes-documentais/DOM-HAB-R1/09_fichas/`, sem
front matter, e a versão governada publicada.

**Reprocessá-las aqui produziria duas coisas ruins ao mesmo tempo:** uma segunda ficha para a mesma
obra, em gaveta que não é a dela, e a aparência de que o eixo `pu-vegetal` tem uma fonte sem ficha.

## 3. O recorte desta frente, declarado

- **Entram:** as 8 fichas `A*` (A01, A02, A03-S1, A04-S1, A05, A06-S1, A07, A08) — cúpula.
- **Não entram:** `P03-01` e `P03-02` — pertencem a `pu-vegetal`, e já estão lá.
- **Não entram:** qualquer fonte dos blocos `B_*` (bambu estrutural, térmica, energia, thin shell),
  `C_*`, `D_*`, `E_*`, `F_*` — dessas, só o que já estiver fichado como cúpula.

**Isso é a razão de a gaveta ter 8 fichas e não 10.** O número 8 não é perda: é o recorte.

## 4. O que fica pendente, e de quem

| item | estado | dono |
|---|---|---|
| as 2 cópias cruas em `DOM-HAB-R1/09_fichas/` seguirem lá | **correto** — pacote histórico não se altera | — |
| `pu-vegetal` ter as 2 fichas governadas | **já tem** | frente `pu-vegetal` |
| o pacote declarar que tem 2 fontes de outro eixo dentro | **pendente** — hoje só o prefixo `P03` sugere | decisão do soberano (é o pacote dele) |
| alguém recontar "10 fichas de cúpula" | **erro provável** — são 8 | quem escrever o próximo relatório |

**Se o soberano quiser**, o caminho é a R4 declarar no ponteiro do pacote que `P03-01`/`P03-02` são
**fonte de outro eixo, custodiada em `pu-vegetal`** — uma linha no manifesto, sem tocar os arquivos.
Fazer isso sem ordem seria alterar o pacote histórico, que é exatamente o que não se faz.
