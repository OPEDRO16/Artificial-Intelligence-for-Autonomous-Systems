from .evitar_dir import EvitarDir
from ecr.hierarquia import Hierarquia
from sae import Direccao


class EvitarObst(Hierarquia):
    def __init__(self):
        comportamentos = [               #contruir uma lista por significado gerador em python
            EvitarDir(direcao)
            for direcao in Direccao
        ]
        super().__init__(comportamentos)