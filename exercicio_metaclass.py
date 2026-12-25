"""
Escreva um programa que:

Crie um dicionário vazio chamado catalogo.

Defina uma metaclasse chamada MetaProduto, herdando de type, com o método __new__(mcs, nome, bases, atributos) que:

Verifique se "preco" está entre os atributos da classe. Se não estiver, lance um TypeError com a mensagem:
A classe Nome deve definir o atributo preco

Crie a classe normalmente com super().__new__(...).

Registre a classe no catalogo, usando o nome da classe como chave.

Retorne a classe criada.

Crie as classes Arroz, Feijao e Macarrao usando metaclass=MetaProduto, com os preços 15.50, 8.90 e 5.60.

Percorra o catalogo e imprima cada produto no formato Nome: R$ 0.00, seguido do total.

Tente criar uma classe Cafe sem o atributo preco, capture o TypeError com try/except e imprima Erro: mensagem.

Exemplo

Entrada: (nenhuma)

Saída:

Arroz: R$ 15.50
Feijao: R$ 8.90
Macarrao: R$ 5.60
Total: R$ 30.00
Erro: A classe Cafe deve definir o atributo preco
"""
#solucao

# Dicionário para armazenar as classes de produtos
catalogo = {}


# Definir metaclasse
class MetaProduto(type):
    def __new__(mcs, nome, bases, atributos):

        # Verificar se a classe possui o atributo preco
        if "preco" not in atributos:
            raise TypeError(
                f"A classe {nome} deve definir o atributo preco"
            )

        # Criar a classe
        nova_classe = super().__new__(mcs, nome, bases, atributos)

        # Registar a classe no catálogo
        catalogo[nome] = nova_classe

        return nova_classe


# Criar classes de produtos
class Arroz(metaclass=MetaProduto):
    preco = 15.50


class Feijao(metaclass=MetaProduto):
    preco = 8.90


class Macarrao(metaclass=MetaProduto):
    preco = 5.60


# Percorrer o catálogo e calcular o total
total = 0

for nome, classe in catalogo.items():
    print(f"{nome}: R$ {classe.preco:.2f}")
    total += classe.preco

print(f"Total: R$ {total:.2f}")


# Testar criação de classe sem o atributo preco
try:
    class Cafe(metaclass=MetaProduto):
        pass

except TypeError as erro:
    print(f"Erro: {erro}")
