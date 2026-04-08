from .estado_contagem import EstadoContagem
from .operador_incremento import OperadorIncremento
from mod.problema import Problema

class ProblemaContagem(Problema):
    def __init__(self, valor_inicial, incrementos, valor_final):
        #inicializa os operadores de acordo com os incrementos dados no problema
        operadores = [OperadorIncremento(incremento) for incremento in incrementos]
        super().__init__(EstadoContagem(valor_inicial), operadores)
        self.__valor_final = valor_final

    def objetivo(self, estado):
        """Verifica se o estado é o estado objetivo retornando um booleano"""
        #neste problema o estado é objetivo se o valor for igual ou superior ao valor final
        return estado.valor >= self.__valor_final
