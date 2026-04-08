from pee.mec_proc.fronteira import Fronteira

import heapq
'''
estrutura de dados PriorityQueue quando inserimos o elemento, ele é inserido por ordem de prioridade
o que se torna muito mais eficiente que estar repetidamente a realizar um sort
heappush = coloca o item por prioridade
heappop = remove e retorna o item
'''

class FronteiraPrior(Fronteira):
    def __init__(self, avaliador):
        # Chama o construtor da classe mãe Fronteira
        super().__init__() 
        self.__avaliador = avaliador

    '''Insere um nó de acordo com a prioridade definida pelo avaliador'''   
    def inserir(self, no):
        no.prioridade = self.__avaliador._prioridade(no)
        # Adiciona o nó à lista de nós, mantendo a ordem de prioridade
        heapq.heappush(self._nos, no) 
        

    def remover(self):
        #Retira o nó com a maior prioridade da lista de nós retornando-o
        return heapq.heappop(self._nos)