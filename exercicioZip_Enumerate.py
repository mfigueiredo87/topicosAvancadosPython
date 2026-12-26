"""
Escreva um programa que:

Leia três linhas:

Os nomes dos produtos, separados por vírgula.

Os preços, separados por espaço (converta para float).

As quantidades, separadas por espaço (converta para int).

Usando zip(), combine nome, preço e quantidade de cada produto.

Usando enumerate() começando em 1, numere cada item e imprima no formato:
1. Nome - 2 x R$ 0.00 = R$ 0.00

Imprima o total da compra (soma de preço × quantidade).

Usando dict(zip(...)), crie um dicionário catalogo com nome → preço e imprima.

Se as listas tiverem tamanhos diferentes, processe apenas até o fim da menor delas. Esse já é o comportamento natural do zip().

Exemplo

Entrada:

Arroz,Feijão,Macarrão
15.50 8.90 5.60
2 1 3
Saída:

1. Arroz - 2 x R$ 15.50 = R$ 31.00
2. Feijão - 1 x R$ 8.90 = R$ 8.90
3. Macarrão - 3 x R$ 5.60 = R$ 16.80
Total: R$ 56.70
Catálogo: {'Arroz': 15.5, 'Feijão': 8.9, 'Macarrão': 5.6}
"""

#resolucao

# 1. Ler as três linhas
nomes = input().split(",")

precos = list(map(float, input().split()))

quantidades = list(map(int, input().split()))


# 2. Combinar os dados usando zip()
produtos = zip(nomes, precos, quantidades)


# 3. Enumerar os produtos e calcular o total
total = 0

for numero, (nome, preco, quantidade) in enumerate(produtos, start=1):

    subtotal = preco * quantidade

    print(f"{numero}. {nome} - {quantidade} x R$ {preco:.2f} = R$ {subtotal:.2f}")

    total += subtotal


# 4. Imprimir o total da compra
print(f"Total: R$ {total:.2f}")


# 5. Criar o catálogo usando dict(zip())
catalogo = dict(zip(nomes, precos))

print("Catálogo:", catalogo)
