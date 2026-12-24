"""
Escreva um programa que:
1. Leia duas linhas:
   - A primeira com os nomes dos produtos separados por vírgula.
   - A segunda com os preços separados por espaço (na mesma ordem dos nomes).
2. Usando map() com float, crie a lista precos com os preços convertidos.
3. Usando map() com uma lambda, crie a lista com_desconto com todos os preços com 10% de desconto, arredondados para 2 casas decimais.
4. Defina uma função criar_etiqueta(nome, preco) que retorne um texto no formato Nome: R$ 0.00.
5. Usando map() com criar_etiqueta e as duas listas (nomes e preços), crie a lista etiquetas.
6. Imprima as listas de preços e de descontos e, depois, cada etiqueta em uma linha.
Exemplo

Entrada:
1. Arroz,Feijão,Macarrão
2. 15.50 8.90 6.80
Saída:
1. Preços: [15.5, 8.9, 6.8]
2. Com desconto: [13.95, 8.01, 6.12]
3. Arroz: R$ 15.50
4. Feijão: R$ 8.90
5. Macarrão: R$ 6.80
"""

# 1. Ler os dados
nomes = input().split(',')
valores = input().split()

# 2. Converter os preços para float
precos = list(map(float, valores))

# 3. Aplicar 10% de desconto
com_desconto = list(map(lambda preco: round(preco * 0.90, 2), precos))

# 4. Criar a função
def criar_etiqueta(nome, preco):
    return f"{nome}: R$ {preco:.2f}"

# 5. Criar etiquetas usando map()
etiquetas = list(map(criar_etiqueta, nomes, precos))

# 6. Imprimir os resultados
print(f"Preços: {precos}")
print(f"Com desconto: {com_desconto}")

for etiqueta in etiquetas:
    print(etiqueta)
