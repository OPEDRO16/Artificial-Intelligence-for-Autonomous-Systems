from abc import ABC, abstractmethod

"""Classe abstrata que define um comportamento"""
class Comportamento(ABC):
    @abstractmethod
    def ativar(self,percecao):
        """Método que devolve a ação a executar pelo agente"""
