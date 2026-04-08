from .estimulo_obst import EstimuloObst
from .resposta_evitar import RespostaEvitar
from ecr.reacao import Reacao


class EvitarDir(Reacao):
    def __init__(self, direcao):
        super().__init__(EstimuloObst(direcao),RespostaEvitar(direcao))