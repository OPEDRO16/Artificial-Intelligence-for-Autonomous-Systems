from pee.melhor_prim.aval.avaliador_sof import AvaliadorSof
from pee.melhor_prim.procura_informada import ProcuraInformada


class procuraSofrega(ProcuraInformada):
    def __init__(self):
        avaliador = AvaliadorSof()
        super().__init__(avaliador)