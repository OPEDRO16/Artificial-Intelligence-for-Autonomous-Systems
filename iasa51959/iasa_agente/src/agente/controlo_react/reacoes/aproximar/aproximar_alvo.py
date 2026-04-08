from .aproximar_dir import AproximarDir
from ecr.prioridade import Prioridade
from sae import Direccao

'''
AproximarAlvo é uma classe que herda de Prioridade que por sua vez é um Comportamento_Composto que recebe no seu contrutor comportamentos
'''
class AproximarAlvo(Prioridade):
    def __init__(self):
        comportamentos = [  #contruir uma lista por significado gerador em python
            # AproximarDir(Direccao.NORTE),AproximarDir(Direccao.SUL),AproximarDir(Direccao.LESTE),AproximarDir(Direccao.OESTE) 
            AproximarDir(direcao)
            for direcao in Direccao
        ]
        super().__init__(comportamentos)

