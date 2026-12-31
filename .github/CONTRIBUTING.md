# Como contribuir

O Acervo Soberania Tecnológica reúne as fichas e os estudos que dão base ao [ALMANAKÊ TAKWARA](https://takwara.academy/). Todo trabalho é bem-vindo e será avaliado, sem compromisso de publicação automática. A decisão final é de Fabio Takwara.

*English speakers: see [In English](#in-english) below.*

## Pelo formulário

Use o formulário, em [português](https://docs.google.com/forms/d/e/1FAIpQLSfh-j3i6Y7wbYSGLE3QzN_EK8OJ9H6y8IRcnduaVc8GboOEsQ/viewform) ou em [inglês](https://docs.google.com/forms/d/e/1FAIpQLSfTNsquKAYdVGGXPFzVaP34aAsQPMNt8k-lR2mOdMOc0-_Mug/viewform?hl=en), para propor um artigo, indicar uma pesquisa, tese ou ensaio, ou pedir a inclusão do seu trabalho. Ele não exige conta no GitHub.

Antes de pedir a inclusão, procure o seu sobrenome na [busca do ALMANAKÊ](https://takwara.academy/busca/).

## Por Pull Request

Use este caminho para corrigir ou completar um texto que já está no repositório. Basta uma conta gratuita no GitHub, e tudo pode ser feito no navegador:

1. Abra o arquivo em [docs/analyses](../docs/analyses) e clique no lápis, acima do texto.
2. Clique em *Fork this repository*. O GitHub cria uma cópia na sua conta, e o original não muda.
3. Faça a alteração e confira em *Preview*.
4. Clique em *Commit changes…*, resuma a mudança em uma frase e clique em *Propose changes*.
5. Dê um título, explique o motivo, indique a fonte com link ou DOI e clique em *Create pull request*.

O passo a passo oficial está na [documentação do GitHub](https://docs.github.com/pt/repositories/working-with-files/managing-files/editing-files).

## O que ajuda na avaliação

- Trate de um assunto por pedido.
- Mostre a prova: página, tabela ou trecho da fonte que sustenta a correção.
- Separe o que a fonte diz do que é interpretação sua.
- Não envie PDFs nem cópias de obras protegidas. Envie o link ou o DOI.
- Não inclua dados pessoais: tudo o que você envia fica público.

## A verificação automática

Pedidos vindos de fora podem criar ou alterar arquivos `.md` dentro de `docs/analyses/`. A verificação recusa alterações em outros lugares, arquivos apagados e outros formatos. Se o seu caso for esse, descreva a proposta no formulário.

Se criar um arquivo novo, copie o cabeçalho (as linhas entre `---`) de um texto da mesma pasta e troque os dados pelos seus. A verificação confere esse cabeçalho.

Você não precisa preencher a lista de validação do modelo de Pull Request nem declarar `FRENTE`: essas exigências são para o trabalho interno. O GitHub pode esperar a liberação de um mantenedor para rodar a verificação. Verde significa apenas que o formato está certo; o conteúdo sempre passa por leitura humana.

## In English

All work is welcome and will be considered, with no commitment to automatic publication. The final decision rests with Fabio Takwara.

- **Form:** to propose an article, recommend a study, thesis, or essay, or ask for your work to be included, use the [form in English](https://docs.google.com/forms/d/e/1FAIpQLSfTNsquKAYdVGGXPFzVaP34aAsQPMNt8k-lR2mOdMOc0-_Mug/viewform?hl=en).
- **Pull request:** to correct an existing text, open the file in [docs/analyses](../docs/analyses), click the pencil, choose *Fork this repository*, make the change, and follow *Propose changes* and *Create pull request*. Explain the reason and give the source with a link or DOI. See the [GitHub documentation](https://docs.github.com/en/repositories/working-with-files/managing-files/editing-files).
- **Scope:** outside requests may add or change `.md` files in `docs/analyses/` only. Do not send PDFs, copies of protected works, or personal data. You can leave the internal checklist and the `FRENTE` field blank.
