"""
Escreva um programa que:

Crie uma lista vazia chamada precos.

Use um laço while com o operador walrus para ler o nome de um produto na própria condição do laço, repetindo enquanto o nome for diferente de fim:
while (produto := input()) != "fim":

Dentro do laço:

Leia o preço (float) e adicione à lista precos.

Imprima Adicionado: Nome - R$ 0.00.

Depois do laço, use um if com o operador walrus para guardar a quantidade de produtos na variável quantidade e testar se é 3 ou mais:

Se for, o frete é grátis: imprima N produtos: frete grátis!

Senão, o frete é R$ 10,00: imprima N produtos: frete de R$ 10.00

Imprima o total (soma dos preços + frete) com duas casas decimais.

O operador walrus está disponível a partir do Python 3.8.

Exemplo

Entrada:

Arroz
15.50
Feijão
8.90
Macarrão
5.60
fim
Saída:

Adicionado: Arroz - R$ 15.50
Adicionado: Feijão - R$ 8.90
Adicionado: Macarrão - R$ 5.60
3 produtos: frete grátis!
Total: R$ 30.00
"""
#resolucao

precos = []

while (produto := input()) != "fim":
    preco = float(input())
    precos.append(preco)

    print(f"Adicionado: {produto} - R$ {preco:.2f}")


if (quantidade := len(precos)) >= 3:
    frete = 0
    print(f"{quantidade} produtos: frete grátis!")
else:
    frete = 10
    print(f"{quantidade} produtos: frete de R$ {frete:.2f}")


total = sum(precos) + frete
print(f"Total: R$ {total:.2f}")
