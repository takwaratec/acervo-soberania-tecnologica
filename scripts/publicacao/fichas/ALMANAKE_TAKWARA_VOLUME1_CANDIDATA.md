# ALMANAKÊ TAKWARA — Volume 1: edição inaugural, dezembro de 2026

```
STATUS=CANDIDATA_NAO_HOMOLOGADA
TIPO_DOCUMENTAL=ficha-de-metadados-candidata
FRENTE=ORCID-ZENODO-R1
DATA=2026-12-29
AUTORIZACAO_OBSERVADA=decisão editorial de 28/12/2026 (PRs #37/#44, TakwaraTec-Acervo-Web)
DOI=NENHUM (não reservar, não publicar)
BLOQUEIO=encerramento efetivo do Número 1 + homologação + autorização específica do soberano
```

Esta ficha é a **primeira objeto candidato** da infraestrutura mínima
(`scripts/publicacao/`). Não é manifesto de depósito, não reserva DOI, não afirma composição
fechada e não homologa nada. Campos marcados `A DEFINIR` exigem decisão do titular no ato
próprio.

## Identificação

| campo | valor | estado |
|---|---|---|
| Título provisório | ALMANAKÊ TAKWARA — Volume 1: edição inaugural, dezembro de 2026 | proposto em PR #37/#44 |
| Objeto (id interno) | `ALMANAKE-TAKWARA-VOLUME-1` | candidato |
| Criador | Takwara, Fabio — ORCID `0000-0001-8815-3885` | canônico desde 19/12/2026 |
| Afiliação | A DEFINIR (não inventar vínculo institucional) | decisão do titular |
| Tipo de recurso (Zenodo) | A CONFERIR no formulário vigente (coletânea de artigos; proposta preliminar: Publication › Other) | decisão do titular |
| Versão | `1.0` (proposta) | a confirmar |
| Idioma | `por` (PT-BR); EN/ES somente se homologados e autorizados | a confirmar |
| Licença | decisão do titular (coerente com depósitos anteriores: CC BY 4.0) | A DECIDIR |
| Data de publicação | será a data efetiva do depósito; **não antecipar** | A DEFINIR no depósito |
| Comunidade Zenodo | nenhuma (padrão do Acervo) | a confirmar |

## Resumo candidato (rascunho, sujeito a revisão)

> ALMANAKÊ TAKWARA — Volume 1 reúne a composição inaugural (dezembro de 2026) do jornal
> científico, educativo e socioambiental ALMANAKÊ TAKWARA: os artigos efetivamente publicados e
> autorizados no período, apresentados com sumário e Nota do Editor, preservando autoria,
> referências, versões dos textos e procedência. É um recorte estável da edição; o site permanece
> cumulativo e continua recebendo novos artigos segundo homologação do corpus científico.

## Palavras-chave candidatas

jornalismo científico; bambu; soberania tecnológica; bioeconomia comunitária; justiça climática
— lista a confirmar no fechamento (não usar como definitiva).

## Proveniência (a preencher no encerramento do Número 1)

- Repositório: `takwaratec/TakwaraTec-Acervo-Web` — branch base e commit do corte: A DEFINIR.
- Pacote: Markdown dos artigos efetivamente publicados e autorizados + sumário + Nota do Editor;
  cada arquivo com SHA-256 e tamanho no manifesto final (formato `TAKWARATEC_PUBLICACAO_MANIFESTO_R1`).
- Traduções: somente se homologadas e autorizadas; não duplicar destaque por idioma.
- Excluir: dados de formulários, credenciais, material privado ou operacional; não reapresentar
  obra previamente depositada como inédita.

## Obras/DOIs componentes

PENDENTE: depende do encerramento do Número 1. No manifesto final, relacionar cada obra com DOI
quando já existente e registrar `related_identifiers` do volume para os DOIs conceituais
pertinentes (ex.: `hasPart`). Não inferir DOI nem listar obra como inédita.

## Condições de prontidão (checklist)

- [ ] Número 1 encerrado efetivamente (publicação contínua conforme decisão de 28/12/2026).
- [ ] Homologação documental do corpus dos artigos a incluir.
- [ ] Commit congelado da composição no Acervo-Web e SHA-256 de cada Markdown.
- [ ] Decisão de licença, tipo de recurso, afiliação e keywords finais.
- [ ] Manifesto validado (`publicacao.py validar` → ok) e simulação aprovada (`simular`).
- [ ] Autorização soberana literal para reservar DOI e depositar (`depositar`), separada da
      autorização para publicar (`publicar`).
- [ ] Verificação DataCite–ORCID ativa (se o titular tiver habilitado o Auto-Update) ou
      importação manual planejada.

Até que todas as condições se cumpram: **NÃO DEPOSITAR, NÃO PUBLICAR, NÃO RESERVAR DOI.**
