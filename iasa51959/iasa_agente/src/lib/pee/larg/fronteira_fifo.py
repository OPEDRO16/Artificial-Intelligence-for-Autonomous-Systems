from pee.mec_proc.fronteira import Fronteira


class FronteiraFifo(Fronteira):
    '''
    Fronteira FIFO (First In First Out) é uma fronteira que retira o primeiro nó adicionado à lista de nós.
    Isto é o primeiro nó adicionado é o primeiro a ser retirado.
    '''

    def inserir(self, no):
        self._nos.append(no) # Adiciona o nó ao final da lista
       