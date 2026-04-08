from abc import ABC, abstractmethod


class Avaliador(ABC):

    @abstractmethod
    def _prioridade(self, no):
        '''Retorna um Double'''
