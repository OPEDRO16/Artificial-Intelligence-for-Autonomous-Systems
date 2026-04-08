from .explorar_com_memoria.explorar_com_memoria import ExplorarComMemoria
from .evitar.evitar_obst import EvitarObst
from ecr.hierarquia import Hierarquia
from .aproximar.aproximar_alvo import AproximarAlvo
from .explorar.explorar import Explorar


class Recolher(Hierarquia):
    '''
    Recolher é uma classe que herda de Hierarquia que por sua vez é um Comportamento_Composto que recebe no seu contrutor comportamentos
    '''
    def __init__(self):
        super().__init__([EvitarObst(), AproximarAlvo(), ExplorarComMemoria(), Explorar()])