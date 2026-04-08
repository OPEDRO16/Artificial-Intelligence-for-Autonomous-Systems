from abc import ABC, abstractmethod

"""Interface que abstrai um planeador, obriga a um contrato q obriga ao método planear"""
class Planeador(ABC):
    
    @abstractmethod
    def planear(self,modelo_plan,objetivos):
        '''retorna um plano'''