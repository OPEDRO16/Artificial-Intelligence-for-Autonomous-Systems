from pee.mec_proc.fronteira import Fronteira

class FronteiraLifo(Fronteira):
    '''
    Fronteira LIFO (Last In First Out) é uma fronteira que retira o último nó adicionado à lista de nós.
    Isto éo último nó adicionado é o primeiro a ser retirado.
    '''

    def inserir(self, no):
        self._nos.insert(0, no)  # Adiciona o nó ao início da lista