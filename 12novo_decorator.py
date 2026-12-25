from decorator import my_decorator, uppercase_decorator, split_string

@my_decorator
def my_function():
    print("Dentro da funcao.")
    
my_function()

@uppercase_decorator
def text():
    return "Hello World"
print(text())

@split_string
@uppercase_decorator
def text_split():
    return "Gosto muito deste curso"
print(text_split())

@uppercase_decorator
def texto():
    return "Estou usando decorator e é muito interessante."
print(texto())