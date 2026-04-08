from abc import ABC, abstractmethod

"""Interface que abstrai um planeador, obriga a um contrato q obriga ao método planear"""
class ModeloPlan(ABC):
    
    @abstractmethod
    def obter_estado(self):
        '''retorna um estado'''

    @abstractmethod
    def obter_estados(self):
        '''retorna uma lista de estados'''

    @abstractmethod
    def obter_operadores(self):
        '''retorna uma lista de operadores'''