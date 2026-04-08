from .estimulo_alvo import EstimuloAlvo
from ..resposta.resposta_mover import RespostaMover
from ecr.reacao import Reacao

'''
AproximarDir é uma classe que herda de Reacao que por sua vez é um Comportamento simples
'''
class AproximarDir(Reacao):
    def __init__(self, direcao):
        super().__init__(EstimuloAlvo(direcao), RespostaMover(direcao)) 
        