from .estado_contagem import EstadoContagem
from mod.operador import Operador

'''
representam operadores do tipo incremento
'''
class OperadorIncremento(Operador):
    def __init__(self, incremento):
        self.__incremento = incremento

    """Classe que define um operador de incremento"""
    def aplicar(self, estado):
        """Incrementa o valor do estado devolvendo um novo estado incrementado"""
        EstadoSucessor = EstadoContagem(estado.valor + self.incremento)
        return EstadoSucessor

    def custo(self, estado, estadoSucessor):
        """Retorna o custo da ação de incremento """
        #neste problema o custo é o quadrado do incremento
        return self.incremento**2
    
    @property
    def incremento(self):
        return self.__incremento
    
    