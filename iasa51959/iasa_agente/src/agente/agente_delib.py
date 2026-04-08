from agente.controlo_lib.controlo_delib import ControloDelib
from plan.plan_pee.planeador_pee import PlaneadorPEE
from sae import Agente

"""
Agente deliberativo consegue deliberar antecipando o futuro realizando um planeamento
"""
class AgenteDelib(Agente):

    '''
    Construtor da classe AgenteDelib
    '''
    def __init__(self):
        super().__init__()	
        self.__controlo = ControloDelib(PlaneadorPEE())

    '''
    Assim como fizemos em java, o método executar, prececiona o ambiente
    e processa a perceção, devolvendo a ação a ser executada, neste momento
    a percecao é ignorada pois ele so explora, mais tarde a perceção será utilizada 
    '''
    def executar(self):
        percecao = self._percepcionar()
        acao = self.__controlo.processar(percecao)
        self.__controlo.mostrar(self.vista)
        self._actuar(acao) 