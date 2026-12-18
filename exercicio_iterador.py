"""
Exercício 19 - Iterador
Escreva um programa que:

Leia uma linha com os nomes dos produtos do carrinho separados por vírgula (sempre haverá pelo menos 2 produtos) e transforme em uma lista chamada carrinho.

Crie um iterador a partir da lista usando iter() e guarde na variável caixa.

Use next() duas vezes para imprimir o primeiro e o segundo item.

Use um laço for sobre o iterador caixa (e não sobre a lista) para imprimir os itens restantes.

Por fim, chame next() mais uma vez com o valor padrão "Carrinho vazio" e imprima o resultado.

Exemplo

Entrada:

Arroz,Feijão,Macarrão,Café
Saída:

Primeiro item: Arroz
Segundo item: Feijão
Restante: Macarrão
Restante: Café
Carrinho vazio
"""

#resolucao

# 1. Ler os produtos e transformar numa lista
carrinho = input().split(",")

# 2. Criar um iterador a partir da lista
caixa = iter(carrinho)

# 3. Utilizar next() para obter os dois primeiros produtos
print("Primeiro item:", next(caixa))
print("Segundo item:", next(caixa))

# 4. Percorrer os restantes elementos do iterador
for produto in caixa:
    print("Restante:", produto)

# 5. Tentar obter o próximo elemento com valor padrão
print(next(caixa, "Carrinho vazio"))
