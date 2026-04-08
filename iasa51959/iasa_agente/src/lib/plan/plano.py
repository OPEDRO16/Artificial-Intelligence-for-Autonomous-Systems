from abc import ABC, abstractmethod

"""Interface que define um Plano"""
class Plano(ABC):
    
    @abstractmethod
    def obter_accao(self,estado):
        '''retorna um operador que representa a açao a executar no estado passado como parametro'''

    @abstractmethod
    def mostrar(self,vista):
        '''mostra o plano na vista'''