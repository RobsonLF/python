#Métodos úteis dos dicionários em python
"""
1. len ------------> quantidade de chaves
2. keys -----------> iterável com as chaves
3. values ---------> iterável com valores
4. items ----------> iterável com chaves e valores
5. setdefault ----> adiciona valor se a chave não existir
6. copy ----------> retorna uma cópia rasa (shallow copy)
7. get -----------> obtém uma chave
8. pop -----------> Apaga um item com a chave específica(del)
9. popitem -------> Apaga o último item adicionado
10. update -------> Atualiza um dicionário com outro

Dunder metodos - são os métodos que começam e terminam com dois underlines
"""

pessoa = {
    'nome': 'Robson Luis',
    'sobrenome': 'Ferreira',
    'idade': 45,
    'altura': 1.75,
    #'peso': 80
}
#==============LEN===================
#print(len(pessoa))
#print (pessoa.__len__())
#==============KEYS===================
"""
#print(list(pessoa.keys()))
for chave in pessoa.keys():
    print(chave)
"""
#==============VALUES===================
"""
print(list(pessoa.values()))
for valor in pessoa.values():
    print(valor)
"""
#==============ITEMS===================
"""
print(list(pessoa.items()))
for chave, valor in pessoa.items():
    print(chave, valor)
"""
#==============SET DEFAULT===================
pessoa.setdefault('peso', 0)
print(pessoa['peso'])
#==============VALUES===================