"""
Considere a tupla de produtos abaixo, que já deve estar no seu código. Ela é uma tupla de tuplas, portanto imutável:

python

produtos = (("Arroz", 15.50), ("Feijão", 8.90), ("Macarrão", 5.60), ("Café", 18.90), ("Sal", 2.10))
Escreva um programa que:

Importe reduce do módulo functools.

Defina as seguintes funções puras (que não alteram nada fora delas e sempre retornam o mesmo resultado para a mesma entrada):

eh_caro(produto): retorna True se o preço for maior que R$ 10,00.

criar_desconto(percentual): função de ordem superior que retorna uma nova função. A função retornada recebe um produto e devolve uma nova tupla (nome, preco_com_desconto), com o preço arredondado para 2 casas.

somar_precos(acumulado, produto): retorna o acumulado somado ao preço do produto.

Crie a função desconto_10 = criar_desconto(10).

Monte o pipeline sem usar for nem while:

filter() com eh_caro para selecionar os produtos caros;

map() com desconto_10 para aplicar o desconto;

reduce() com somar_precos para calcular o total.

Imprima os produtos caros com desconto, o total e a tupla original, para mostrar que ela não foi alterada.

Exemplo

Entrada: (nenhuma)

Saída:

Caros com desconto: [('Arroz', 13.95), ('Café', 17.01)]
Total: R$ 30.96
Originais: (('Arroz', 15.5), ('Feijão', 8.9), ('Macarrão', 5.6), ('Café', 18.9), ('Sal', 2.1))
"""

#resolucao

from functools import reduce

produtos = (
    ("Arroz", 15.50),
    ("Feijão", 8.90),
    ("Macarrão", 5.60),
    ("Café", 18.90),
    ("Sal", 2.10)
)

# 1. Verifica se o produto custa mais de R$ 10
def eh_caro(produto):
    return produto[1] > 10


# 2. Cria uma função que aplica desconto
def criar_desconto(percentual):

    def aplicar_desconto(produto):
        nome, preco = produto
        novo_preco = round(preco * (1 - percentual / 100), 2)
        return (nome, novo_preco)

    return aplicar_desconto


# 3. Soma os preços dos produtos
def somar_precos(acumulado, produto):
    return acumulado + produto[1]


# 4. Cria a função de desconto de 10%
desconto_10 = criar_desconto(10)


# 5. Pipeline funcional
produtos_caros = filter(eh_caro, produtos)

produtos_com_desconto = list(map(desconto_10, produtos_caros))

total = reduce(somar_precos, produtos_com_desconto, 0)


# 6. Apresentação dos resultados
print("Caros com desconto:", produtos_com_desconto)
print(f"Total: R$ {total:.2f}")
print("Originais:", produtos)
