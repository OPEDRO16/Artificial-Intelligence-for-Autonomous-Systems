from .controlo_react.controlo_react import ControloReact
from .controlo_react.reacoes.recolher import Recolher
from sae import Agente


class AgenteReact(Agente):
    '''
    Construtor da classe AgenteReact que inicializa o controlo do agente com o comportamento explorar com uma probabilidade de 0.7 de rotaçao (valor usado em aula)
    '''
    def __init__(self):
        super().__init__()	
        self.__controlo = ControloReact(Recolher())

    '''
    Assim como fizemos em java, o método executar, prececiona o ambiente
    e processa a perceção, devolvendo a ação a ser executada, neste momento
    a percecao é ignorada pois ele so explora, mais tarde a perceção será utilizada 
    '''
    def executar(self):
        percecao = self._percepcionar()
        acao = self.__controlo.processar(percecao)
        self._actuar(acao)