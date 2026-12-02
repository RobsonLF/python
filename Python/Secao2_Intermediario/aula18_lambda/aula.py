#Função Lambda em python
#A função lambda é uma função como qualquer outra
#Porém são funções anônimas que contém apenas uma linha.
#Ou seja, tudo deve ser contido dentro de uma única expressão.
lista = [
    {'nome': 'Robson', 'idade': 45},
    {'nome': 'Maria', 'idade': 30},
    {'nome': 'João', 'idade': 20},
    {'nome': 'José', 'idade': 25},
    {'nome': 'Ana1', 'idade': 35},
] 
#Altera a lista
#lista.sort(key=lambda item: item['idade'])

l = sorted(lista, key=lambda item: item['idade'], reverse=True)

for item in l:
    print(item)