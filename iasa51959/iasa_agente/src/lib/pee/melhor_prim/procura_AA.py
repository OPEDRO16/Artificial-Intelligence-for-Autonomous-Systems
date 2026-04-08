from pee.melhor_prim.aval.avaliador_AA import AvaliadorAA
from pee.melhor_prim.procura_informada import ProcuraInformada


class procuraAA(ProcuraInformada):
    def __init__(self):
        avaliador = AvaliadorAA()
        super().__init__(avaliador)