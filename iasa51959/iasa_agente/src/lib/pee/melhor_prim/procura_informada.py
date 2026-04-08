from pee.melhor_prim.procura_melhor_prim import ProcuraMelhorPrim

class ProcuraInformada(ProcuraMelhorPrim):
    def procurar(self, problema,heuristica):
        #uso da propriedade como se fosse um atributo
        self._avaliador.heuristica = heuristica 
        return super().procurar(problema)