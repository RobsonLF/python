#Função para executar a função lambda
def executar(funcao, *args):
    return funcao(*args)
#Referencia para a função lambda
"""
def criar_multiplicador(multiplicador):
    def multiplica(numero):
        return numero * multiplicador
    return multiplica
"""
#Correspondente lambda da referencia
duplica = executar(lambda m:lambda n: m * n, 2) #2 é o parametro para a primeira lambda
print(duplica(5)) # 5 é o parametro para a segunda lambda