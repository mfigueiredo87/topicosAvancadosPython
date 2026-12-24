"""
Escreva um programa que:

Leia duas linhas:

A primeira com os nomes dos produtos separados por vírgula. Atenção: a linha pode ter vírgulas sobrando, gerando nomes vazios (ex.: Arroz,,Feijão,).

A segunda com os preços separados por espaço.

Usando filter() com None, crie a lista produtos sem os nomes vazios.

Converta os preços para float e guarde na lista precos.

Usando filter() com uma lambda, crie a lista caros com os preços acima de R$ 10,00.

Defina uma função eh_promocao(preco) que retorne True se o preço for menor que R$ 5,00 e False caso contrário.

Usando filter() com eh_promocao, crie a lista promocoes.

Imprima as três listas no formato do exemplo.

Exemplo

Entrada:

Arroz,,Feijão,Café,
15.50 8.90 4.99 18.90 3.20
Saída:

Produtos: ['Arroz', 'Feijão', 'Café']
Acima de R$ 10: [15.5, 18.9]
Promoções: [4.99, 3.2]
"""

# resolucao


# 1. Ler os dados
nomes = input().split(',')
valores = input().split()

# 2. Remover nomes vazios usando filter() com None
produtos = list(filter(None, nomes))

# 3. Converter os preços para float
precos = list(map(float, valores))

# 4. Filtrar preços acima de R$ 10,00 usando lambda
caros = list(filter(lambda preco: preco > 10, precos))

# 5. Criar função para identificar promoções
def eh_promocao(preco):
    return preco < 5.00

# 6. Filtrar preços promocionais
promocoes = list(filter(eh_promocao, precos))

# 7. Imprimir os resultados
print(f"Produtos: {produtos}")
print(f"Acima de R$ 10: {caros}")
print(f"Promoções: {promocoes}")
