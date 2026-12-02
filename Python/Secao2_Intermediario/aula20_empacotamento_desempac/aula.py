#Empacotamento e desempacotamento de dicionarios
a, b = 1, 2

a, b = b, a
print (a, b) # 2 1

pessoa = {
    'nome': 'João',
    'sobrenome': 'Santos',
}
dados_pessoa = {
    'idade': 30,
    'altura': 1.75,
}
pessoa_completa = {**pessoa, **dados_pessoa}
print(pessoa_completa) # {'nome': 'Robson', 'sobrenome': 'Santos'} {'idade': 30, 'altura': 1.75}


def mostro_argumentos_nomeados(*args, **kargs):
    for chave, valor in kargs.items():
        print(f'{chave}: {valor}')

mostro_argumentos_nomeados(**pessoa_completa) # nome: João sobrenome: Santos idade: 30 altura: 1.75