from ecr.comportamento import Comportamento
from sae import Avancar


class ExplorarComMemoria(Comportamento):
    def __init__(self, dimMax = 100):
        self.__dimMax = dimMax
        self.__memoria = []

    '''
    A situação é representada como uma tupla `(posicao, direccao)`, que encapsula a posição e a direção do agente.
    caso a situaçao não se encontre na memoria do agente, adiciona-se a nova situação à memoria até ao limite máximo definido.
    Se a memória atingir o limite máximo, a situação mais antiga é removida.
    O método retorna a ação de avançar, indicando que o agente deve continuar a se mover na direção atual caso tenha encontrado uma nova situação.
    Pelo contrário, não faz nada caso a situação já exista na memória atribuindo o movimento do agente ao explorar comum.
    '''
    def ativar(self,percecao):
        situacao = percecao.posicao, percecao.direccao
        if situacao not in self.__memoria:
            self.__memoria.append(situacao)
            if len(self.__memoria) >= self.__dimMax:
                self.__memoria.pop(0)
            return Avancar()
