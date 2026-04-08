from pee.melhor_prim.aval.avaliador_heur import AvaliadorHeur

class AvaliadorAA(AvaliadorHeur):
    ''' 
    f(n) = g(n) + h(n)
    '''
    def _prioridade(self, no):
        return no.custo + self.heuristica.h(no.estado)