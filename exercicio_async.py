"""
Escreva um programa que:

Importe o módulo asyncio.

Defina uma função assíncrona consultar_preco(produto, preco, tempo) que:

Espere tempo segundos usando await asyncio.sleep(tempo) (simulando a resposta de um fornecedor).

Imprima Nome: R$ 0.00.

Retorne o preço.

Defina uma função assíncrona main() que:

Use asyncio.gather() para executar ao mesmo tempo as três consultas abaixo:ProdutoPreçoTempo (s)Arroz15.500.6Feijão8.900.2Macarrão5.600.4

Imprima o total dos preços retornados com duas casas decimais.

Execute main() com asyncio.run().

Observe que os produtos são impressos na ordem em que terminam de ser consultados, e não na ordem em que foram chamados. Isso mostra que as consultas rodaram ao mesmo tempo.

Exemplo

Entrada: (nenhuma)

Saída:

Feijão: R$ 8.90
Macarrão: R$ 5.60
Arroz: R$ 15.50
Total: R$ 30.00
"""

#solucao

import asyncio


async def consultar_preco(produto, preco, tempo):
    await asyncio.sleep(tempo)
    print(f"{produto}: R$ {preco:.2f}")
    return preco


async def main():
    resultados = await asyncio.gather(
        consultar_preco("Arroz", 15.50, 0.6),
        consultar_preco("Feijão", 8.90, 0.2),
        consultar_preco("Macarrão", 5.60, 0.4)
    )

    total = sum(resultados)
    print(f"Total: R$ {total:.2f}")


asyncio.run(main())
