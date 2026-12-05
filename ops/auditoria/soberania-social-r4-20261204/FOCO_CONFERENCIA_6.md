# CONFERÊNCIA 6 — os 60, dos quais 6 sobreviveram, dos quais 1 era real

Rodada 5: `(B3) = SAO_DEFEITOS`, `VEREDITO = FAIL`. Você apontou um caso concreto — as taxas e o
quadruplicou/80% citados em `l. 8852, 8864` — e ele era real. Esta rodada é sobre o conjunto, e o resultado
exige de você uma distinção que eu não quero fazer sozinho.

Antes: `python3 conferir_pacote.py` → esperado `rc=0`.

## Primeiro, o caso que você nomeou — corrigido

Aquele parágrafo citava `l. 8852, 8864` e afirmava 4,5 / 2,3 / 2,9 / 5,3 / 3,9 / 1,6 / +300 / +80 / 9% / 20%.
Agora:

- abertura do tipo intermediário e os dois períodos de crescimento intenso → `l. 8818–8827`
- as taxas → `l. 8828–8836` (é onde estão «4,5 por cento», «5,3», «3,9» e «1,6 por habitante»)
- produto real «quadruplica», quantum +80%, importações 9% e 20% → `l. 8845–8853`

## Segundo: os 60 → 6 → 0, e por que você tem de desconfiar do zero

Eu tratei os 60 um por um. **Dos 60, apenas 6 resistiram à análise, e 5 deles eram defeito do meu instrumento,
não da ficha:**

| classe | quantos | veredito |
|---|---|---|
| número escrito **por extenso** no original («cinquenta por cento», «nineteen») | ~35 | falso positivo — o instrumento só procurava dígitos |
| faixa de **anos** com hífen («1829-30», «1842-43», «1804-12») | ~15 | falso positivo — número de ano lido como dado |
| referência bibliográfica («Nota 142», «p. 30», «vol. VI») | ~4 | falso positivo — referência lida como dado |
| **número real fora da linha citada** | **6 → 1** | defeito |

**Os defeitos reais que sobraram desses 60, e que eu corrigi:**

- `≥90% da renda` citava `l. 1864, 1865, 1913, 1921` — os «90 por cento» estão em **1866**; virou `1864–1866`
- `tarifa de 50% em 1810` citava `l. 3811` — «geral de 50% ad valorem» está em **3812**
- `uniformização de 15% ad valorem` citava `3647, 3650...` — está em **3648**
- o bloco das projeções citava `9080, 9081` para 1,6 / 2,0 / 620 / 2,4 / 225 — tudo em **9073–9086**

**E é aqui que eu peço que você não confie em mim:** o zero final saiu **depois** de eu ensinar o instrumento a
reconhecer numeral por extenso (português e inglês), faixa de ano e referência bibliográfica. Cada melhoria
removeu falso positivo — mas cada melhoria também **pode** esconder um defeito real: se o capítulo contém
«cinquenta por cento» falando de outra coisa, o `50%` da ficha passa sem estar na linha certa. Eu não sei medir
isso automaticamente, e não vou declarar que sei.

## O que eu peço

**(A)** Rode `material/conferir_numeros.py`. Ele devolve `rc=0` com 707 números conferidos. **Confira se o
instrumento, como está, ainda mede o que diz medir** — em especial o mapa de numerais por extenso. Se você achar
que ele ficou permissivo demais, isso é `FAIL`, e o conserto é meu.

**(B)** Escolha você mesmo 10 números da ficha — de preferência dos blocos «Números citados pelo autor» — e
verifique contra `material/FURTADO-1959.json`. **Esta é a única medida que não depende do meu instrumento.**

**(C)** O `limites_de_conferencia` no front matter da ficha declara que a conferência item a item dos blocos por
capítulo não foi feita linha a linha. Ele continua lá. É suficiente como declaração, ou você quer que a ficha
diga mais?

```
(A) INSTRUMENTO_MEDE_O_QUE_DIZ = SIM | NAO (por quê)
(B) AMOSTRA_INDEPENDENTE = <n de 10 conferem; liste as divergências>
(C) LIMITES_DECLARADOS = SUFICIENTE | INSUFICIENTE
VEREDITO_CONFERENCIA_6 = PASS | PARTIAL | FAIL
```

Se `(A)` = NAO ou `(B)` tiver divergência, o veredito é `FAIL` e eu corrijo — não peço merge.
