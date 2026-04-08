from .comportamento import Comportamento #um ponto é import relativo a pasta atual, ou seja, a pasta onde este arquivo se encontra, o que significa que o arquivo comportamento.py está na mesma pasta que este arquivo, imports absolutos provem do PythonPath
from abc import ABC, abstractmethod

class ComportComp(Comportamento, ABC): #ComportComp implementa ABC e Comportamento
    def __init__(self, comportamentos):
        self.__comportamentos = comportamentos
    
    def ativar(self, percecao):
        acoes = [] #lista de acoes vazia inicialmente
        for comportamento in self.__comportamentos: #para cada comportamento na lista comportamentos, ativar o comportamento e adicionar a acao a lista de accoes
            acao = comportamento.ativar(percecao)
            if acao: #se o comportamento não produzir açoes, não adicionar a lista de açoes pois nao existe, None é uma marca logo não pode ser "!="
                acoes.append(acao)
        if acoes: # é redundante porque se a lista de accoes for vazia, o if transmite a afirmaçao para false, (o que é o mesmo que len(accoes) == 0)
            return self.selecionar_acao(acoes) #entrega toda a lista de açoes ao mecanismo de seleçao de açoes que retorna a açao a realizar
    
    @abstractmethod
    def selecionar_acao(self, acoes):
        """Seleciona o comportamento a executar retorna a acao a executar"""