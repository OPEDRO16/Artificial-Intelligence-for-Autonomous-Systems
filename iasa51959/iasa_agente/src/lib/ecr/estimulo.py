from abc import ABC, abstractmethod

"""Classe abstrata que define um estímulo"""
class Estimulo(ABC):
    @abstractmethod
    def detetar(self,percecao):
        """Detecta um estímulo em uma percepção"""
