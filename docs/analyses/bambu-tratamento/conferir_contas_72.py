#!/usr/bin/env python3
"""Recalcula as contas da seção 7.2 e confere se os números estão no texto.

Motivo: o gate da prévia não faz conta. As catorze verificações conferem forma, citação
e localização, e um número falso como "22.500 litros" passa por todas elas. Este script
fecha a classe: ele parte das premissas impressas no documento (concentração medida,
limite de comparação, volume da piscina, volume do balde) e recalcula cada resultado,
exigindo que o valor calculado apareça no parágrafo daquele elemento.

Não é auditoria de fonte: as premissas vêm do texto e são as mesmas que a peça declara.
O que ele prova é que a aritmética, dado o que a peça afirma, fecha.

LIMITE CONHECIDO, e ele não é sanável por este método: a lista de números permitidos é um
vocabulário, e vocabulário não distingue um número legítimo repetido de um número inventado com
o mesmo valor. Inserir "20 dias" no parágrafo do cobre passa, porque "20" é o volume do balde e
já está no vocabulário. O que este verificador garante é (a) que os valores calculados aparecem
e (b) que nenhum número fora do vocabulário aparece — o que pegou "22.500 litros" e "0,42 litro".
Ele não substitui conferência de fonte nem auditoria de tese.

Uso:  python3 docs/analyses/bambu-tratamento/conferir_contas_72.py
Saída: uma linha por conta, OK/FALHA, e código 1 se qualquer conta divergir.
"""
import pathlib
import re
import sys

AQUI = pathlib.Path(__file__).resolve().parent
PECA = AQUI / "estado-da-arte-tratamento-bambu.md"

PISCINA_L = 50 * 25 * 2 * 1000  # 2.500.000 L, dimensões declaradas na própria seção
BALDE_L = 20
CAIXA_L = 2500  # caixa d'água residencial referida na correção


def fmt_br(n, casas=0):
    """Formata no padrão do documento: ponto de milhar, vírgula decimal."""
    s = f"{n:,.{casas}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def confere(trecho, candidatos):
    """True se algum dos textos candidatos aparece no trecho."""
    return any(c in trecho for c in candidatos)


def main():
    texto = PECA.read_text()
    falhas = []

    i = texto.find("## 7.2")
    j = texto.find("### 7.3")
    sec = texto[i:j]
    if i < 0 or j < 0:
        print("FALHA: seção 7.2 ou 7.3 não encontrada")
        return 1

    def paragrafo(marcador):
        k = sec.find(marcador)
        if k < 0:
            return ""
        fim = sec.find("\n\n", k)
        return sec[k:fim if fim > 0 else len(sec)]

    casos = []

    # Arsênio: 59,45 mg/L contra 0,01 mg/L de água doce classe 1
    razao = 59.45 / 0.01
    casos.append(("Arsênio", "**Arsênio, 59,45", [
        fmt_br(razao),                                  # 5.945 vezes
        "420 litros",                                    # 420,5 arredondado na redação
        fmt_br(BALDE_L * razao),                        # 118.900 litros
        "cinquenta caixas",                              # 47,56 arredondado na redação
    ], {"razao": razao, "piscina": PISCINA_L * 0.01 / 59.45, "balde": BALDE_L * razao}))

    # Cromo: 54,28 mg/L contra 0,05 mg/L
    razao = 54.28 / 0.05
    casos.append(("Cromo", "**Cromo, 54,28", [
        "1.086",
        fmt_br(PISCINA_L * 0.05 / 54.28),               # 2.303
        fmt_br(BALDE_L * razao),                        # 21.712
    ], {"razao": razao, "piscina": PISCINA_L * 0.05 / 54.28, "balde": BALDE_L * razao}))

    # Fluoreto: 27 mg/L contra 1,5 mg/L (régua de classificação de resíduo)
    razao = 27 / 1.5
    casos.append(("Fluoreto", "**Fluoreto, 27", [
        "18 vezes", "139 mil litros",                    # 138.889 arredondado na redação
        fmt_br(BALDE_L * razao, 0),                     # 360
    ], {"razao": razao, "piscina": PISCINA_L * 1.5 / 27, "balde": BALDE_L * razao}))

    # Cobre: 1,0 mg/L contra 0,009 mg/L — a conta que a R2 pegou errada
    razao = 1.0 / 0.009
    casos.append(("Cobre", "**Cobre, 1,0", [
        "111 vezes",
        "111 litros de volume final",                   # volume final por litro
        "110 litros de água limpa",                     # água acrescentada = final - 1 L
        fmt_br(BALDE_L * razao),                        # 2.222 litros de volume final
        "2.202 litros de água limpa",                   # água acrescentada ao balde
    ], {"razao": razao, "um_litro": razao, "balde": BALDE_L * razao}))

    # Boro: 5,0 contra 0,5 e 2,4 contra 0,5
    casos.append(("Boro", "**Boro, 5,0", ["10 vezes", "quase cinco vezes"], {"razao": 5.0 / 0.5, "consumo": 2.4 / 0.5}))

    # Arsênio no solo: (46,3 - 30) / 30
    casos.append(("Arsênio no solo", "**Arsênio no solo", ["54%"], {"pct": (46.3 - 30) / 30 * 100}))

    # números que podem aparecer em cada parágrafo: premissas impressas, resultados calculados e
    # as redações arredondadas que o texto usa. Qualquer outro número é suspeito — é assim que
    # "22.500 litros" é pego, e não apenas pela ausência do valor certo.
    PERMITIDOS = {
        "Arsênio": {"59,45", "0,01", "5.945", "420", "2.500.000", "2,5", "20", "118.900", "119", "2.500",
                    "cinquenta", "48", "21", "1"},
        "Cromo": {"54,28", "0,05", "1.086", "2.303", "2.500", "20", "21.712", "nove", "1", "9"},
        "Fluoreto": {"27", "1,5", "18", "139", "mil", "360", "2.500", "20", "18"},
        "Cobre": {"1,0", "0,009", "111", "110", "2.222", "2.202", "20", "1"},
        "Boro": {"5,0", "0,5", "10", "2,4", "4,8", "quase cinco", "1"},
        "Arsênio no solo": {"46,3", "30", "54"},
    }

    def numeros(trecho):
        # citações carregam número de obra e de página, e não são conta: saem antes da extração
        limpo = re.sub(r"\{\{[^}]*\}\}", " ", trecho)
        return set(re.findall(r"\d+(?:[.,]\d+)*", limpo))

    for nome, marcador, esperados, medidas in casos:
        p = paragrafo(marcador)
        if not p:
            print(f" {nome:<18} FALHA parágrafo não encontrado")
            falhas.append(nome)
            continue
        faltando = [e for e in esperados if e not in p]
        estranhos = sorted(n for n in numeros(p) if n not in PERMITIDOS[nome])
        ok = not faltando and not estranhos
        detalhe = " ".join(f"{k}={v:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".") for k, v in medidas.items())
        print(f" {nome:<18} {'OK ' if ok else 'FALHA'} {detalhe}"
              + (f" | ausente: {faltando}" if faltando else "")
              + (f" | NÚMERO NÃO CALCULADO: {estranhos}" if estranhos else ""))
        if not ok:
            falhas.append(nome)

    # volume da piscina declarado
    if f"{fmt_br(PISCINA_L)} litros" in texto:
        print(f" {'Piscina':<18} OK  {fmt_br(PISCINA_L)} litros")
    else:
        print(f" {'Piscina':<18} FALHA volume declarado não confere com 50x25x2 m")
        falhas.append("piscina")

    print(f"\nRESULTADO: {'CONSISTÊNCIA ARITMÉTICA OK (verificação parcial, não gate de verdade)' if not falhas else 'DIVERGE EM ' + ', '.join(falhas)}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
