from abc import ABC, abstractmethod

class Fronteira(ABC):
    '''
    Fronteira representa o conjunto de nós que ainda não foram expandidos que correspondem ás folhas da árvore de procura.
    O seu critério de expansão depende do tipo de busca a ser utilizada.
    A fronteira começa vazia visto que a busca começa no nó inicial.
    '''
    def __init__(self):
        self.iniciar()

    def iniciar(self):
        self._nos = []

    @abstractmethod
    def inserir(self,no):
        '''numa fronteira LIFO inserirá no inicio'''
        '''numa fronteira FIFO inserirá no fim'''
        '''insere nó na fronteira'''

    def remover(self):
        return self._nos.pop(0) #remove o primeiro nó da fronteira, devolvendo o mesmo
    
    @property
    def vazia(self):
        return len(self._nos) == 0 #se a lista de nós for vazia, a fronteira é vazia