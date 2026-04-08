from abc import ABC, abstractmethod
from pee.mec_proc.mecanismo_procura import MecanismoProcura

#tive de colocar o ABC apos o MecanismoProcura porque dava erro ao executar
class ProcuraGrafo(MecanismoProcura,ABC):
    def _iniciar_memoria(self):
        super()._iniciar_memoria()
        #Dicionário que armazena os nós que já foram expandidos.
        self._explorados = {}

    '''
    Método que memoriza o nó, ou seja, adiciona o nó à fronteira e à lista de nós explorados
    fazendo uso do método _mantem() para verificar se o nó já foi explorado ou não.
    '''
    def _memorizar(self, no):
        if self._manter(no):
            #Se o nó não estiver nos explorados, adiciona o nó à fronteira
            super()._memorizar(no)
            
            #Adiciona o nó à lista de nós explorados através de uma chave que é o estado do nó
            #Estamos a associar ao estado do nó o nó em si
            self._explorados[no.estado] = no

    @abstractmethod
    def _manter(self,no):
        '''Método que dá verdade ou falso se for para manter ou não, ou seja se o nó ja estiver nos explorados sai'''