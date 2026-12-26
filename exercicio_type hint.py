"""
Escreva um programa que:

Crie a variável catalogo com a anotação dict[str, float] e os valores:
{"Arroz": 15.50, "Feijão": 8.90, "Macarrão": 5.60}

Defina as funções abaixo com type hints em todos os parâmetros e no retorno:FunçãoParâmetrosRetornoO que fazbuscar_precocatalogo: dict[str, float], produto: strfloat | NoneRetorna o preço do produto ou None se não existircalcular_totalprecos: list[float]floatRetorna a soma dos preçosaplicar_descontovalor: float, percentual: int = 10floatRetorna o valor com desconto, arredondado para 2 casasexibir_resumodescricao: str, valor: floatNoneImprime Descrição: R$ 0.00

No programa principal:

Busque e imprima o preço do Arroz e do Café no catálogo.

Calcule o total dos preços do catálogo e exiba com exibir_resumo.

Aplique o desconto padrão ao total e exiba com exibir_resumo.

Exemplo

Entrada: (nenhuma)

Saída:

Arroz no catálogo: 15.5
Café no catálogo: None
Total: R$ 30.00
Com desconto: R$ 27.00
"""

# resultado

# 1. Catálogo com anotação de tipo
catalogo: dict[str, float] = {
    "Arroz": 15.50,
    "Feijão": 8.90,
    "Macarrão": 5.60
}


# 2. Função para buscar o preço de um produto
def buscar_preco(catalogo: dict[str, float], produto: str) -> float | None:
    return catalogo.get(produto)


# 3. Função para calcular o total
def calcular_total(precos: list[float]) -> float:
    return sum(precos)


# 4. Função para aplicar desconto
def aplicar_desconto(valor: float, percentual: int = 10) -> float:
    return round(valor * (1 - percentual / 100), 2)


# 5. Função para exibir um resumo
def exibir_resumo(descricao: str, valor: float) -> None:
    print(f"{descricao}: R$ {valor:.2f}")


# 6. Programa principal

# Buscar produtos
preco_arroz = buscar_preco(catalogo, "Arroz")
preco_cafe = buscar_preco(catalogo, "Café")

print("Arroz no catálogo:", preco_arroz)
print("Café no catálogo:", preco_cafe)

# Calcular total
total = calcular_total(list(catalogo.values()))
exibir_resumo("Total", total)

# Aplicar desconto padrão de 10%
total_com_desconto = aplicar_desconto(total)
exibir_resumo("Com desconto", total_com_desconto)
