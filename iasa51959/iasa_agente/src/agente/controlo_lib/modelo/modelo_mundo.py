from agente.controlo_lib.modelo.estado_agente import EstadoAgente
from agente.controlo_lib.modelo.operador_mover import OperadorMover
from plan.modelo.modelo_plan import ModeloPlan
from sae.ambiente.direccao import Direccao
import math

from sae.ambiente.elemento import Elemento

class ModeloMundo(ModeloPlan):

    def __init__(self):
        self.__estado = None
        self.__estados = []
        self.__elementos = {}
        self.__operadores = [OperadorMover(self, direcao) for direcao in Direccao]
        self.__alterado = False

    '''
    Propriedades read only
    '''
    @property
    def alterado(self):
        return self.__alterado
    
    @property
    def elementos(self):
        return self.__elementos
    
    '''
    implementação do operador in, para verificar se o estado existe no mundo
    '''
    def __contains__(self, estado):
        return estado in self.__estados

    def obter_estado(self):
        return self.__estado

    def obter_estados(self):
        '''retorna todos os estados do mundo'''
        return self.__estados

    def obter_operadores(self):
        return self.__operadores

    def obter_elemento(self, estado):
        '''retorna o elemento do estado'''
        return self.__elementos.get(estado.posicao) # se o estado não existir, retorna None valor padrão do get

    def distancia(self, estado):
        '''retorna a distancia entre o estado passado e o estado atual do agente no mundo'''
        return math.dist(estado.posicao, self.__estado.posicao)

    def atualizar(self, percecao):
        '''
        atualiza estado atual do agente
        se tiver existido alteracao do ambiente, atualiza os estados e os elementos do mundo
        '''
        self.__estado = EstadoAgente(percecao.posicao)
        self.__alterado = self.__elementos != percecao.elementos
        if self.__alterado:
            self.__elementos = percecao.elementos
            self.__estados = [EstadoAgente(posicao) for posicao in percecao.posicoes]

    def mostrar(self,vista):
        '''
        posicao, elemento = (posicao, elemento)
        obtemos todas as posicoes e elementos do mundo
        '''
        '''
        para cada posicao e elemento do mundo, se o elemento for um alvo ou obstaculo, mostra o elemento na vista
        '''
        for posicao, elemento in self.__elementos.items():
            if elemento in [Elemento.ALVO, Elemento.OBSTACULO]:
                vista.mostrar_elemento(posicao,elemento)
        vista.marcar_posicao(self.__estado.posicao)
        '''
        marca a posicao do agente
        '''
