from abc import ABC, abstractmethod

from .solucao import Solucao
from .no import No

class MecanismoProcura(ABC):

    '''
    Classe que define um mecanismo de procura.
    Um mecanismo de procura é um algoritmo que procura uma solução para um problema usando uma fronteira de nós para memoria.
    '''
    def __init__(self, fronteira):
        self._fronteira = fronteira

    @property
    def nos_processados(self):
        return No.nos_criados
    
    @property
    def nos_em_memoria(self):
        return No.nos_em_memoria
    
    def _iniciar_memoria(self):
        #memorizar os nós por expandir
        self._fronteira.iniciar()
    
    def _memorizar(self, no):
        #adicionar nó a fronteira
        self._fronteira.inserir(no)
    
    '''
    implementa o algoritmo de procura em profundidade, iremos fazer mais tarde o algoritmo de procura em largura mas nesta aula apenas realizamos este.
    Procura em profundidade ocorre explorando os nós filhos de um nó antes de explorar os nós irmãos.
    isto é são explorados primeiros os nós sucessores de um nó anterior antes de explorar os nós no mesmo nível.

    '''
    def procurar(self, problema):
        #iniciar a memoria
        self._iniciar_memoria()
        #criar o nó inicial
        no = No(problema.estado_inicial)
        #memorizar o nó inicial
        self._memorizar(no)
        #enquanto houver nós na fronteira
        while not self._fronteira.vazia:
            no_atual = self._fronteira.remover()
            if problema.objetivo(no_atual.estado):
                #se o nó é a solução devolve a solução que termina neste nó
                return Solucao(no_atual)
            for no_sucessor in self._expandir(problema, no_atual):
                #cada nó sucessor é adicionado à fronteira
                self._memorizar(no_sucessor)
        return None
    
    '''
    expande o nó, devolvendo uma lista com os nos sucessores
    '''
    def _expandir(self, problema, no):
        sucessores = []
        estado = no.estado
        for operador in problema.operadores:
            estado_sucessor = operador.aplicar(estado)
            if estado_sucessor is not None:
                custo = no.custo + operador.custo(estado, estado_sucessor)
                no_sucessor = No(estado_sucessor, operador, no, custo)
                sucessores.append(no_sucessor)
        return sucessores