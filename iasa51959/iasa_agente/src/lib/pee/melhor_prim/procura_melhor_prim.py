from abc import ABC
from pee.mec_proc.procura_grafo import ProcuraGrafo
from pee.melhor_prim.fronteira_prior import FronteiraPrior

#mudança na extensao da classe, anteriormente herdava MecanismoProcura que era o que eu pensava ter ouvido o professor falar, no entanto, ao corrigir o codigo para o colocar funcional
#percebi, vendo os slides que esta classe herda de ProcuraGrafo, e não de MecanismoProcura
class ProcuraMelhorPrim(ProcuraGrafo,ABC):

    def __init__(self,avaliador):
        self._avaliador = avaliador 
        fronteira = FronteiraPrior(avaliador)
        self.estados_repetidos = 0  # contador de estados repetidos, (mudança de propriedade para atributo publico desde a ultima entrega, para facilitar o acesso visto que foi apenas um exercicio extra que não importa para o funcionamento)
        super().__init__(fronteira)

    '''retorna um booleano a indicar se o nó é pra manter'''
    def _manter(self,no):
        ''' 
        Se o nó não estiver nos explorados ou se o custo do nó for menor que o cust
        Caso contrário retorna False
        se o estado for repetido, incrementa o contador de estados repetidos
        '''
        #mudança desde a ultima entrega, incrementa o contador de estados repetidos estava a ser realizado no resultado do if errado
        if no.estado not in self._explorados or no.custo < self._explorados[no.estado].custo:
            return True  
        else:
            self.estados_repetidos += 1
            '''se o estado for repetido, retorna False'''	
            return False


        