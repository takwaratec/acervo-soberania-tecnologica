---
tipo_documental: instrumento-de-pesquisa
estado_documental: em-revisao-documental
titulo: "Base de prospecção: quantos estabelecimentos poderiam ser investigados para o curso experimental"
data_revisao: 2026-12-12
responsavel_curadoria: Fabio Takwara
gaveta: educacao-catedra
frente: EDUCACAO-CATEDRA
fonte_primaria: "Observatório Nacional da EPT (painel MEC), alimentado pelo Censo Escolar 2025 do INEP — via API, 8 bases JSON custodiadas"
proveniencia: "custodia privada da frente; sha256 de cada peça em CUSTODIA_EDUCACAO_20261212.json"
nota_de_conferencia: "11.672 estabelecimentos, 7.938 estaduais, 648 federais; eixo Recursos Naturais: 243 federais e 1.198 estaduais"
---

# Base de prospecção: quantos estabelecimentos poderiam ser investigados para o curso experimental

Levantamento com fonte de dados oficial, feito depois de a busca por norma terminar no art. 12 da Portaria SETEC 29/2025: **o curso
experimental é a condição de existência do curso técnico de bambu.**

## O que foi medido, e com que dado

**Fonte:** Observatório Nacional da Educação Profissional e Tecnológica, painel público do MEC, API por instituição e por curso,
alimentada pelo **Censo Escolar 2025** do INEP. Consultado hoje.

**O que a contagem é:** número de **estabelecimentos que já ofertam curso técnico** no eixo tecnológico informado, em 2025. **O que
ela não é:** número de lugares com oficina, área de cultivo ou carga horária para bambu — e **não é contagem de quem poderia criar
o curso experimental.** É o **universo a investigar**: ofertar curso no eixo não demonstra competência para autorizar curso
experimental, interesse institucional, docentes, infraestrutura disponível ou orçamento.

## O Brasil que oferta curso técnico em 2025

**11.672 estabelecimentos.** Por dependência: **7.938 estaduais**, 2.935 privadas, **648 federais**, 151 municipais.

**A rede pública que oferta curso técnico no país é sobretudo estadual — doze vezes maior que a federal em número de
estabelecimentos.** Ler isso como "capacidade instalada" exige um passo que o dado não dá: medir prontidão de cada instituição.

## O eixo que interessa: Recursos Naturais

É o eixo do CNCT que reúne agricultura, agropecuária, florestas, agroecologia, zootecnia — as áreas afins ao bambu.

- **Federais: 243 estabelecimentos.** Pela **classificação dos nomes da base** — o campo de entidade vem abreviado, "IFRO - CAMPUS
  ..." —, **231 se identificam como campi de Institutos Federais**, de 38 siglas distintas, em **27 unidades da Federação**. **Essa
  contagem é classificação minha sobre os nomes, e não número oficial de campi**: confrontar com a relação oficial de unidades dos
  IFs é passo separado, não feito aqui. Os maiores: IF Baiano (14), IFAM (13), IFPA (13), IFMA (12), IFCE (11), IFMT (11), IFPI (10), IFES (10),
  IF Goiano (10).
- **Estaduais: 1.198 estabelecimentos**, em **26 unidades da Federação**. Concentração: **Minas (244)**, São Paulo (226), Paraná
  (168), Bahia (143), Piauí (60), Ceará (51), Paraíba (46).

**Os cursos efetivamente ofertados nesse eixo, nas duas redes:** Agricultura, Agroecologia, Agronegócio, Agropecuária, Apicultura,
Aquicultura, Cafeicultura, **Florestas**, Fruticultura, Geologia, Mineração, Pesca, Recursos Pesqueiros e Zootecnia. **Nenhuma
denominação de bambu.**

## A conclusão que o dado sustenta

**O que o dado sustenta:** há **1.441 estabelecimentos públicos** — 1.198 estaduais e 243 federais — que já ofertam curso técnico no
eixo em que o bambu entraria, espalhados por 26 e 27 unidades da federação. **O que o dado não sustenta:** que todos possam criar
curso experimental. Ofertar curso num eixo é condição necessária para ser investigado, e não suficiente para ser capaz.

**O gargalo é menor do que a dispersão sugere — mas com a formulação certa.** O art. 12 da Portaria SETEC 29/2025 não abre a porta
a todos: ele cria uma **condição de admissibilidade** para uma proposta de inclusão. **Um curso experimental que cumpra os
requisitos do art. 12 pode tornar admissível uma proposta de inclusão no catálogo; se aprovada, a inclusão pode orientar ofertas de
outras instituições**, sujeitas às regras de cada sistema de ensino. É um degrau, não um atalho.

## Os limites, declarados

- a contagem é de **estabelecimentos**, não de campi com estrutura adequada
- **"OUTROS" domina as estaduais** (1.123 de 1.198): a base não identifica o sistema mantenedor no nome, e não atribuí rede por
  suposição. Os sistemas identificáveis são **ETEC** (43, São Paulo), **Escolas Família Agrícola** (18) e **CEEP** (14, Paraná)
- a API **não filtra por nome de curso**; a busca por bambu foi feita nas denominações e nos textos normativos
- **não se mediu** se cada estabelecimento tem oficina, área de cultivo ou carga horária para bambu

## O que falta para isso virar proposta de financiamento

A auditoria foi clara: a contagem é ponto de partida, não plano. Para uma proposta, faltariam ainda, no mínimo:

- **instituições e locais-alvo nomeados** — não "1.198 estaduais", mas quais
- **validação com cada sistema de ensino** sobre autorização e requisitos do curso experimental
- **diagnóstico de prontidão por escola**: oficina, área de cultivo, docentes, carga horária
- **demanda**: estudantes que se inscreveriam, empregadores que contratariam
- **desenho pedagógico, docentes e insumos**
- **custos de implantação e de operação**
- **critérios de elegibilidade e contrapartida**, se houver edital
- **metas, cronograma e indicadores**

**Nada disso está no pacote.** O que o pacote entrega é o universo a investigar e o rito que a oferta teria de cumprir.

## Limites desta peça, declarados pela triagem de 2026-12-12

- **O número vem da API, não da página.** O que está custodiado como página do Observatório tem **567 bytes e 60 caracteres**. O dado se sustenta nas **8 bases JSON** de `dados/`, e é a elas que a citação deve apontar.
- **A contagem de 231 campi de Institutos Federais é classificação sobre nomes**, como a própria peça declara — não é número oficial de campi. Confrontar com a relação oficial dos IFs é passo separado e **não foi feito**.
- **"Universo a investigar" não é "capacidade instalada".** Ofertar curso técnico no eixo Recursos Naturais não demonstra docência, oficina, área de cultivo ou orçamento para bambu. A peça diz isso; quem citar o número precisa repetir.
