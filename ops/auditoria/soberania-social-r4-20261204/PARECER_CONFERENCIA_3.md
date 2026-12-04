FURO_8 = PARCIAL | O portão agora impede `PASS` sem manifesto independente: N1 registra `PARTIAL` e a dispensa de 45 citações. A prova dessas citações continua incompleta, então o furo não está totalmente resolvido.

```text
FURO_8 = PARCIAL
EVIDENCIA = material/portao_custodia_e_citacao.py:471; material/SAIDA_N1_CANONICA.txt:2; material/FOCO_CONFERENCIA_3.md:15
VEREDITO_CONFERENCIA_3 = PARTIAL
ACHADOS_NOVOS = 1
```

O achado novo é de unidade no registro: em `material/portao_custodia_e_citacao.py:472`, `linhas_dispensadas` recebe a contagem de citações dispensadas, não a de linhas. A saída legível identifica corretamente as 45 como citações.