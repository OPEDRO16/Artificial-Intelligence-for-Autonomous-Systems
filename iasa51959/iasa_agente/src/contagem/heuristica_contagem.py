from pee.melhor_prim.heuristica import Heuristica


class HeuristicaContagem(Heuristica):
    def __init__(self,valor_final):
        self.__valor_final = valor_final

    def h(self, estado):
        return abs(estado.id_valor() - self.__valor_final)
