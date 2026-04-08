from pee.mec_proc.mecanismo_procura import MecanismoProcura
from pee.prof.fronteira_lifo import FronteiraLifo

'''
Procura em profundidade é um mecanismo de procura que utiliza uma fronteira LIFO (Last In First Out) para armazenar os nós a serem expandidos.
'''
class ProcuraProfundidade(MecanismoProcura):
    def __init__(self):
        fronteira = FronteiraLifo()  # Fronteira LIFO para profundidade
        super().__init__(fronteira)

