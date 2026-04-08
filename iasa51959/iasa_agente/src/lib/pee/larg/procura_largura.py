from pee.larg.fronteira_fifo import FronteiraFifo
from pee.mec_proc.mecanismo_procura import MecanismoProcura

'''
Procura em largura é um mecanismo de procura que utiliza uma fronteira FIFO (First In First Out) para armazenar os nós a serem expandidos.
'''
class ProcuraLargura(MecanismoProcura):
    def __init__(self):
        fronteira = FronteiraFifo()
        super().__init__(fronteira)