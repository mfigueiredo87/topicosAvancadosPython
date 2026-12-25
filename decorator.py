

def my_decorator(function):
    def wrapper():
        print("Antes de executar a funcao")
        function()
        print("Depois de executar a funcao")
    return wrapper

#funcao para converter em maiusculas
def uppercase_decorator(function):
    def wrapper():
        func = function()
        make_uppercase = func.upper()
        return make_uppercase
    return wrapper

#funcao para dividir a string
def split_string(function):
    def wrapper():
        func = function()
        splited_string = func.split()
        return splited_string
    return wrapper
        