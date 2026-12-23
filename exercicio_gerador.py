"""
Exercício 20 - Gerador
Escreva um programa que:

Defina uma função geradora chamada gerar_parcelas que receba dois argumentos:

total: o valor total da compra (float)

quantidade: o número de parcelas (int)

A função deve usar yield para produzir, uma por vez, uma linha para cada parcela no formato:
Parcela 1/3: R$ 100.00
(o valor de cada parcela é total / quantidade, com duas casas decimais)

Leia o valor total e a quantidade de parcelas e use um laço for sobre o gerador para imprimir todas as parcelas.

Exemplo

Entrada:

300.00
3
Saída:

Parcela 1/3: R$ 100.00
Parcela 2/3: R$ 100.00
Parcela 3/3: R$ 100.00
"""

#solucao

def gerar_parcelas(total, quantidade):
    valor_parcela = total / quantidade

    for i in range(1, quantidade + 1):
        yield f"Parcela {i}/{quantidade}: R$ {valor_parcela:.2f}"


# Ler os dados
total = float(input())
quantidade = int(input())

# Percorrer o gerador e imprimir as parcelas
for parcela in gerar_parcelas(total, quantidade):
    print(parcela)
