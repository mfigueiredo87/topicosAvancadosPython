"""
Escreva um programa que:

Defina um decorator chamado registrar que:

Receba uma função.

Crie uma função interna que aceite quaisquer argumentos (*args e **kwargs).

Antes de chamar a função original, imprima Executando: nome_da_funcao (use o atributo __name__).

Chame a função original com os mesmos argumentos e retorne o resultado dela.

Defina e decore com @registrar as funções:

calcular_total(*precos): retorna a soma dos preços.

aplicar_desconto(valor, percentual): retorna o valor com o desconto aplicado.

No programa principal:

Calcule o total de 15.50, 8.90 e 5.60 e imprima com duas casas decimais.

Aplique 10% de desconto ao total e imprima o resultado.

Exemplo

Entrada: (nenhuma)

Saída:

Executando: calcular_total
Total: R$ 30.00
Executando: aplicar_desconto
Com desconto: R$ 27.00
"""
#resolucao

def registrar(funcao):
    def interna(*args, **kwargs):
        print(f"Executando: {funcao.__name__}")
        return funcao(*args, **kwargs)

    return interna


@registrar
def calcular_total(*precos):
    return sum(precos)


@registrar
def aplicar_desconto(valor, percentual):
    return valor - (valor * percentual / 100)


# Programa principal
total = calcular_total(15.50, 8.90, 5.60)
print(f"Total: R$ {total:.2f}")

total_com_desconto = aplicar_desconto(total, 10)
print(f"Com desconto: R$ {total_com_desconto:.2f}")
