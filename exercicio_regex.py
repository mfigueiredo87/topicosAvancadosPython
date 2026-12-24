"""
Escreva um programa que:

Leia duas linhas:

A primeira com o texto de um pedido, que contém preços no formato R$ 0.00.

A segunda com um código de cupom.

Usando re.findall(), extraia todos os preços do texto (apenas os números, como '15.50'). Números que não estão no formato R$ 0.00, como o número do pedido, não devem ser capturados.

Calcule o total somando os preços encontrados.

Usando re.fullmatch(), valide o cupom. Um cupom é válido se tiver uma ou mais letras maiúsculas seguidas de exatamente 2 dígitos (ex.: PYTHON10).

Imprima os resultados no formato do exemplo.

Exemplo

Entrada:

Pedido 1024: Arroz R$ 15.50, Feijão R$ 8.90, Macarrão R$ 6.75
PYTHON10
Saída:

Preços encontrados: ['15.50', '8.90', '6.75']
Total: R$ 31.15
Cupom válido: PYTHON10
Se o cupom for inválido, a última linha deve ser, por exemplo:

Cupom inválido: python10
"""

#resolucao

import re

# 1. Ler as duas linhas
pedido = input()
cupom = input()

# 2. Extrair os preços do pedido
precos = re.findall(r'R\$ (\d+\.\d{2})', pedido)

# 3. Calcular o total
total = sum(float(preco) for preco in precos)

# 4. Validar o cupom
if re.fullmatch(r'[A-Z]+\d{2}', cupom):
    resultado = f"Cupom válido: {cupom}"
else:
    resultado = f"Cupom inválido: {cupom}"

# 5. Imprimir os resultados
print(f"Preços encontrados: {precos}")
print(f"Total: R$ {total:.2f}")
print(resultado)
