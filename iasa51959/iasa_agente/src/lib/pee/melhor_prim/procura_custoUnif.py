from pee.melhor_prim.aval.avaliador_custoUnif import AvaliadorCustoUnif
from pee.melhor_prim.procura_melhor_prim import ProcuraMelhorPrim


class ProcuraCustoUnif(ProcuraMelhorPrim):
    def __init__(self):
        avaliador = AvaliadorCustoUnif()
        super().__init__(avaliador)
