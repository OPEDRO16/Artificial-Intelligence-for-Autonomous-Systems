from agente.controlo_lib.controlo_delib import ControloDelib
from plan.plan_pdm.planeador_pdm import PlaneadorPDM
from sae.agente.agente import Agente


"""
Agente deliberativo com Planeamento Dinâmico de Markov (PDM).
O agente deliberativo com PDM consegue deliberar antecipando o futuro realizando um planeamento dinâmico de Markov.
"""
class AgenteDelibPDM(Agente):
    
    def __init__(self):
        super().__init__()
        self.__controlo = ControloDelib(PlaneadorPDM(gama=0.95)) # Ajuste do gama para 0.95 porque chegava a uma altura onde o valor propagado era inferior a 1, assim, aumentamos o gama para que o valor propagado seja sempre superior a 1, evitando que o agente fique preso em um ciclo de ações repetitivas com baixo valor de recompensa.
        #com 0.9 (teste do professor) não chega pois o caminho de recompensa é muito longo, com 0.95 já chega ao objetivo)
    

    def executar(self):
        percecao = self._percepcionar()
        acao = self.__controlo.processar(percecao)
        self.__controlo.mostrar(self.vista)
        self._actuar(acao) 