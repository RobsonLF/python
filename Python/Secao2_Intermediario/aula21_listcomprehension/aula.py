'''
List comprehension é uma forma rápida para criar listas a partir de iteraveis
'''
import pprint

def pp(v):
    pprint.pprint(v, sort_dicts=False, width=40)

'''
lista = []
for numero in range(10):
    lista.append(numero)

print(lista)


print(lista1)
'''
# Mapeamento de dados com list comprehension
produtos = [
    {'nome':'p1','preco': 20},
    {'nome':'p2','preco': 10},
    {'nome':'p3','preco': 35},
]
#novos_produtos = [produto for produto in produtos]
#novos_precos = [{**produto, 'preco':produto['preco'] * 1.05} if produto['preco'] > 15 else{**produto} for produto in produtos]

#print(*novos_produtos, sep='\n')
#print(*novos_precos, sep='\n')

#Filtrando dados com list comprehension

#pp(produtos)


lista3 = [n for n in range(10) if n < 5] 
print(lista3)

novos_produtos = [
    {**produto, 'preco':produto['preco']*1.05} if produto['preco'] > 20 else{**produto} for produto in produtos if produto['preco'] > 10
]

pp(novos_produtos)