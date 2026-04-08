from abc import ABC

class AvaliadorHeur(ABC):
    def __init__(self):
        self._heuristica = None
    '''
    Propriedade read and write, ou seja, podem ser lidas e alteradas.
    '''
    @property
    def heuristica(self):
        return self._heuristica
    
    @heuristica.setter
    def heuristica(self, heuristica):
        self._heuristica = heuristica