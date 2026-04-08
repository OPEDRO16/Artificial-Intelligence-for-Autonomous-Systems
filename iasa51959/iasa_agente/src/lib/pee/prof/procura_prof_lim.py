from pee.prof.procura_profundidade import ProcuraProfundidade

'''
Procura em profundidade limitada dilimitamos a profundidade da procura
'''
class ProcuraProfLim(ProcuraProfundidade):

    '''
    Quando temos uma hierarquia de classes, o construtor da superclasse deve ser chamado para inicializar os atributos da superclasse.
    '''
    def __init__(self, prof_max = 10):
        super().__init__()  
        self._prof_max = prof_max

    def _expandir(self, problema, no):
        '''
        Expande o nó no problema dado, mas limita a profundidade da procura assim apenas expande os nós que estão dentro do limite de profundidade.
        '''
        return super()._expandir(problema, no) \
              if no.profundidade < self._prof_max else []
        '''    
        se a profundidade máxima for atingida, não expande o nó e retorna uma lista vazia isto para nao dar erro no método procurar do mecanismo de procura
        assim não rebenta o for
        '''
        '''
        outra forma de fazer seria:
        return super()._expandir(problema, no) \
              if no.profundidade < self._prof_max else []
        aqui o valor de retorno é uma lista vazia se a profundidade máxima for atingida, ou a lista de nós sucessores se não for atingida.
        '''