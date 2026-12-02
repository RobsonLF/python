'''
List comprehension é uma forma rápida para criar listas a partir de iteraveis
'''

'''
lista = []
for numero in range(10):
    lista.append(numero)

print(lista)

lista1 = [numero *2 for numero in range(10)]
print(lista1)
'''

produtos = [
    {'nome':'p1','preco': 20},
    {'nome':'p2','preco': 10},
    {'nome':'p3','preco': 35},
]
novos_produtos = [produto for produto in produtos]
novos_precos = [{**produto, 'preco':produto['preco'] * 1.05} for produto in produtos]

print(*novos_produtos, sep='\n')
print(*novos_precos, sep='\n')