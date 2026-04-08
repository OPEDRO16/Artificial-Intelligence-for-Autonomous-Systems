import random
from ecr.comportamento import Comportamento
from sae import Avancar
from sae import Rodar
from sae import Direccao

'''
O comportamento explorar é um comportamento simples que faz com que o agente se movimente aleatoriamente entre rodar e avançar na direçao atual
É simples por eliminaçao de outros tipos de comportamentos, não pode ser uma reaçao pois não tem estimulos
e não pode ser um comportamento composto pois não tem subcomportamentos
'''
class Explorar(Comportamento):
    '''
    Inicializa o comportamento explorar que ao ser incializado necessita de uma probabilidade de rotaçao, podia ter um valor por defeito
    Alem disto, inicializa uma lista de direçoes possiveis usando o Enum Direccao
    '''
    def __init__(self,probabilidade = 0.7):
        super().__init__()
        self.__probabilidade = probabilidade
        self.__direcoes = list(Direccao)
    
    '''
    O método ativar recebe uma perceção para cumprimento de contrato com a classe Comportamento
    No entanto, esta percecao não é utilizada pois o comportamento explorar não necessita de estimulos
    assim, de acordo com a probabilidade de rotaçao, o agente pode rodar para uma direçao aleatoria ou avançar
    Alem disso, foi nos instruido a utilizar métodos que apenas tenham uma saida, sendo uma boa prática
    '''
    def ativar(self, percecao):
        probs = random.random()
        if probs >= self.__probabilidade:
            return Avancar()
        else:
            return Rodar(random.choice(self.__direcoes))
        