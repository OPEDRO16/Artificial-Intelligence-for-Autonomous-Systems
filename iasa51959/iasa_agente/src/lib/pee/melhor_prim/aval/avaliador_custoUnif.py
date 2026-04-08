from pee.melhor_prim.aval.avaliador import Avaliador


class AvaliadorCustoUnif(Avaliador):
    '''
    f(n) = g(n)
    '''
    def _prioridade(self, no):
        #num avaliador uniforme, a prioridade é o custo do nó
        return no.custo