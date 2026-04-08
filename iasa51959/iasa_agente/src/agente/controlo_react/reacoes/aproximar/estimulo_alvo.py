from ecr.estimulo import Estimulo
from sae import Elemento


class EstimuloAlvo(Estimulo):

    '''
    gama, vai ser levantado à distancia, valor entre 0 e 1
    o calculo da intensidade assemelha-se a sensores fisicos que temos na realidade o sensor de proximidade, que quanto mais longe estamos do obstáculo, menor é a intensidade do sinal que ele devolve.
    '''
    def __init__(self, direcao, gama = 0.9):
        self.__direcao = direcao
        self.__gama = gama

    def detetar(self, percecao):
        elemento, distancia, _  = percecao[self.__direcao] #recebe uma tupla onde temos uma variável anónima "_"   pra quando não quermos utilizar
        intensidade = self.__gama ** distancia if elemento == Elemento.ALVO else 0
        return intensidade