"""Cálculos do artigo em Python 3, apenas biblioteca padrão.
Liu et al. (2026), p. 8, Tabela III, colunas |E| de Control e All Techniques.
Ah-Fat et al. (2020), p. 189, Figura 5 e experimento 4.
Os dados são agregados, sem registros individuais.
"""
import csv
from pathlib import Path

arestas = [('dc', 6360, 478), ('h1', 12930, 316), ('h2', 11210, 249),
           ('h3', 47793, 1154), ('h4', 11258, 999)]
antes = sum(a for _, a, _ in arestas)
depois = sum(b for _, _, b in arestas)
assert (antes, depois) == (89551, 3196)
assert round(100*(antes-depois)/antes, 2) == 96.43

with Path(__file__).with_name('tabela1.csv').open('w', encoding='utf-8-sig', newline='') as arq:
    tabela = csv.writer(arq, delimiter=';')
    tabela.writerow(['Dispositivo', 'Arestas antes', 'Arestas depois', 'Redução (%)'])
    for dispositivo, a, b in arestas + [('Total', antes, depois)]:
        tabela.writerow([dispositivo, a, b, f'{100*(a-b)/a:.2f}'.replace('.', ',')])

# Os eventos benignos pertencem a outro experimento. Não formam uma
# matriz de confusão com as contagens por caso da Figura 5.
grupos = [(118, 125), (120, 125), (11, 11)]
detectados = sum(x for x, _ in grupos)
positivos = sum(n for _, n in grupos)
sensibilidade = detectados / positivos
assert (detectados, positivos) == (249, 261)
assert round(100*sensibilidade, 2) == 95.40
print(f'Sensibilidade por caso: {sensibilidade:.2%}. Não detectados: {positivos-detectados}.')
print(f'Alertas por milhão de eventos legítimos (aprox.): {230/80:.1f}.')
# Cenário hipotético, independente dos dois estudos.
print(f'100 mil sessões: {100*0.95:.0f} detecções e {99900*0.001:.1f} alertas falsos esperados.')
