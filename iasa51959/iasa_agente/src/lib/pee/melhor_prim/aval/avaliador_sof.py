from pee.melhor_prim.aval.avaliador_heur import AvaliadorHeur


class AvaliadorSof(AvaliadorHeur):
    def _prioridade(self, no):
        '''
        f(n) = h(n)
        a priorida é dada pela heurística do nó.
        '''
        return self.heuristica.h(no.estado)