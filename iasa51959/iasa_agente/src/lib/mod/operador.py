from abc import ABC, abstractmethod

"""Classe abstrata que define um Operador"""
'''Açao que pode simular a sua execuçao'''
class Operador(ABC):
    @abstractmethod
    def aplicar(self,estado):
        """
        simula a execuçao do operador no estado passado como parametro
        """

    @abstractmethod
    def custo(self, estado, estadoSucessor):
        """retorna o custo atraves de uma variável double que representa o custo da açao (transiçao de estado) pode 
        corresponder a um tempo ou distancia percorrida etc..."""