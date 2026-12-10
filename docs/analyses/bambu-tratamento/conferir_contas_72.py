#!/usr/bin/env python3
"""Recalcula as contas da seção 7.2 a partir das premissas LIDAS DO TEXTO.

Motivo: o gate da prévia não faz conta. As catorze verificações conferem forma, citação
e localização, e um número falso como "22.500 litros" passa por todas elas.

Como funciona, e é o ponto que a rodada R4 do auditor cobrou: as premissas NÃO são
codificadas aqui. A concentração e o limite saem do padrão "<número> mg/L" (ou mg/kg) do
próprio parágrafo; o volume da piscina sai das dimensões escritas na seção; o volume do
balde sai de "balde comum de construção tem <n> litros". Se o texto mudar uma premissa,
o cálculo muda com ela, e o resultado muda — ou o script cai.

O que ele NÃO prova, declarado porque esconder seria pior:
1. Não audita a fonte. Se a concentração de 59,45 mg/L estiver errada na origem, a conta
   fecha e o número continua errado. Isso é conferência contra PDF.
2. A checagem de "número estranho" usa um vocabulário por elemento. Vocabulário não
   distingue um número legítimo repetido de um número inventado com o mesmo valor —
   inserir "20 dias" no parágrafo do cobre passa, porque "20" é o volume do balde.
3. Cobre as contas da 7.2. Não cobre o resto do documento.

Uso:  python3 docs/analyses/bambu-tratamento/conferir_contas_72.py
Saída: uma linha por conta, OK/FALHA, e código 1 se qualquer conta divergir.
"""
import pathlib
import re
import sys

AQUI = pathlib.Path(__file__).resolve().parent
PECA = AQUI / "estado-da-arte-tratamento-bambu.md"

# vocabulário de números aceitáveis por parágrafo: premissas, resultados e redação arredondada
PERMITIDOS = {
    "Arsênio": {"59,45", "0,01", "5.945", "420", "2.500.000", "2,5", "20", "118.900", "119", "2.500",
                "cinquenta", "48", "21", "1", "118.880"},
    "Cromo": {"54,28", "0,05", "1.086", "2.303", "2.500", "20", "21.712", "21.692", "nove", "1", "9"},
    # O fluoreto mede outRa régua: solubilização (NBR 10006, 1,5 mg/L) classifica resíduo
    # NÃO INERTE; a lixiviação (NBR 10005) usa 150 mg/L e ficou abaixo. Por isso o parágrafo
    # não simula diluição em piscina, e os números 10005/10006/150 são identificadores de
    # norma, não resultados calculados.
    "Fluoreto": {"27", "24", "1,5", "18", "150", "10005", "10006", "dezoito"},
    "Cobre": {"1,0", "0,009", "111", "110", "2.222", "2.202", "20", "1", "0,9"},
    "Boro": {"5,0", "0,5", "10", "2,4", "4,8", "quase cinco", "1"},
}

# redação que arredonda ou nomeia o resultado, e que não pode ser derivada como string
REDACAO = {
    "Arsênio": ["420 litros", "cinquenta caixas"],
    "Cromo": ["1.086", "quase nove caixas"],
    "Fluoreto": ["18 vezes", "dezoito vezes"],
    "Cobre": ["111 vezes", "111 litros de volume final", "110 litros de água limpa", "2.202 litros de água limpa"],
    "Boro": ["10 vezes", "quase cinco vezes"],
}


def numero(txt):
    """Converte número no padrão do documento (ponto de milhar, vírgula decimal)."""
    return float(txt.replace(".", "").replace(",", "."))


def fmt_br(n, casas=0):
    s = f"{n:,.{casas}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def main():
    texto = PECA.read_text()
    falhas = []

    # Ancorado por TÍTULO, não por número: a edição autoral renumerou as partes e a
    # seção deixou de ser 7.2. Número de seção muda; o título da conta não.
    i = texto.find("A conta que traduz concentração em coisa visível")
    j = texto.find("As normas que aparecem no documento")
    if i < 0 or j < 0:
        print("FALHA: seção da conta de concentração ou a seguinte não encontrada")
        return 1
    i = texto.rfind("\n", 0, i)
    sec = texto[i:j]

    def paragrafo(marcador):
        k = sec.find(marcador)
        if k < 0:
            return ""
        fim = sec.find("\n\n", k)
        return sec[k:fim if fim > 0 else len(sec)]

    # premissas de volume, lidas do texto
    dims = re.search(r"(\d+) metros de comprimento, (\d+) de largura e (\d+) de profundidade", sec)
    if not dims:
        print("FALHA: dimensões da piscina não encontradas no texto")
        return 1
    piscina_l = int(dims.group(1)) * int(dims.group(2)) * int(dims.group(3)) * 1000
    print(f" premissas lidas do texto: piscina = {dims.group(1)}x{dims.group(2)}x{dims.group(3)} m = {fmt_br(piscina_l)} L")

    balde = re.search(r"balde comum de construção tem (\d+) litros", sec)
    if not balde:
        print("FALHA: volume do balde não encontrado no texto")
        return 1
    balde_l = int(balde.group(1))
    print(f"                            balde = {balde_l} L")

    def numeros_do(trecho):
        """Números do parágrafo, com sufixo "mil" multiplicado e citações removidas."""
        limpo = re.sub(r"\{\{[^}]*\}\}", " ", trecho)
        achados = []
        for m in re.finditer(r"(\d+(?:\.\d+)*(?:,\d+)?)\s*(mil)?", limpo):
            v = float(m.group(1).replace(".", "").replace(",", "."))
            if m.group(2):
                v *= 1000
            achados.append(v)
        return achados

    def tem(trecho, alvo, tol=0.011):
        """True se algum número do trecho está a menos de ~1% do alvo calculado."""
        return any(abs(v - alvo) <= abs(alvo) * tol for v in numeros_do(trecho))

    # gravidades que cada parágrafo realmente calcula (não se exige o que não é do parágrafo)
    for nome, marcador in [("Arsênio", "**Arsênio, 59,45"), ("Cromo", "**Cromo, 54,28"),
                           ("Fluoreto", "**Fluoreto, 27"), ("Cobre", "**Cobre, 1,0"),
                           ("Boro", "**Boro, 5,0")]:
        p = paragrafo(marcador)
        if not p:
            print(f" {nome:<18} FALHA parágrafo não encontrado")
            falhas.append(nome)
            continue
        vals = re.findall(r"([\d.,]+)\s*mg/L", p)
        if len(vals) < 2:
            print(f" {nome:<18} FALHA premissas mg/L não encontradas (achou {vals})")
            falhas.append(nome)
            continue
        conc, lim = numero(vals[0]), numero(vals[1])
        razao = conc / lim
        alvos = {}
        if nome == "Cobre":
            # volume final por litro = razão; água acrescentada = razão - 1 L
            alvos = {"volume final por litro": razao, "água acrescentada": razao - 1,
                     "volume final do balde": balde_l * razao, "água do balde": balde_l * razao - balde_l}
        elif nome == "Boro":
            alvos = {"razão de lançamento": razao}
        elif nome == "Fluoreto":
            # Só a razão: 27/1,5 = 18. Não há simulação de diluição porque a régua é a de
            # solubilização (classificação de resíduo), não a de água de corpo receptor.
            alvos = {"razão": razao}
        else:
            alvos = {"razão": razao, "piscina": piscina_l * lim / conc, "balde": balde_l * razao}
        ausentes = [k for k, v in alvos.items() if not tem(p, v)]
        # número fora do vocabulário continua sendo o detector de valor inventado
        estranhos = sorted(n for n in re.findall(r"\d+(?:[.,]\d+)*", re.sub(r"\{\{[^}]*\}\}", " ", p))
                           if n not in PERMITIDOS[nome])
        ok = not ausentes and not estranhos
        leitura = f"conc={conc} limite={lim} razao={razao:.2f}"
        print(f" {nome:<18} {'OK ' if ok else 'FALHA'} {leitura}"
              + (f" | sem o valor calculado: {ausentes}" if ausentes else "")
              + (f" | NÚMERO NÃO CALCULADO: {estranhos}" if estranhos else ""))
        if not ok:
            falhas.append(nome)

    # arsênio no solo: mg/kg — o percentual também é recalculado e comparado ao texto
    p = paragrafo("**Arsênio no solo")
    if p:
        vals = re.findall(r"([\d.,]+)\s*mg/kg", p)
        if len(vals) >= 2:
            medido, limite = numero(vals[0]), numero(vals[1])
            if limite == 0:
                print(f" {'Arsênio no solo':<18} FALHA limite zero no texto")
                falhas.append("solo")
            else:
                pct = (medido - limite) / limite * 100
                no_texto = [float(x.replace(",", ".")) for x in re.findall(r"(\d+(?:,\d+)?)\s*%", p)]
                ok = any(abs(v - pct) <= max(abs(pct) * 0.011, 0.6) for v in no_texto)
                print(f" {'Arsênio no solo':<18} {'OK ' if ok else 'FALHA'} lido: {medido} e {limite} mg/kg -> {pct:.1f}% | no texto: {no_texto}")
                if not ok:
                    falhas.append("solo")
        else:
            print(f" {'Arsênio no solo':<18} FALHA premissas mg/kg não encontradas")
            falhas.append("solo")

    print(f"\nRESULTADO: {'CONSISTÊNCIA ARITMÉTICA OK (verificação parcial, não gate de verdade)' if not falhas else 'DIVERGE EM ' + ', '.join(falhas)}")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
