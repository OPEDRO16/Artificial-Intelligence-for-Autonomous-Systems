from .comportamento import Comportamento #um ponto é relativo a pasta atual, ou seja, a pasta onde este arquivo se encontra

class Reacao(Comportamento):
    def __init__(self,estimulo,resposta):
        self.__estimulo = estimulo #Estimulo é privado logo a variavel possui 2 underlines antes do nome
        self.__resposta = resposta #... o mesmo para Resposta
    
    """
    retorna a acao caso a intensidade seja maior que 0 ou None caso contrario (default do python)
    açao é uma variavél explicita no diagrama sequencial, logo é o retorno do metodo activar da resposta
    """
    def ativar(self,percecao):
        intensidade = self.__estimulo.detetar(percecao)    #assim como no diagrama sequencial, é chamado o metodo detectar do estimulo retornando uma intensidade
        if intensidade > 0:     #dentro do diagrama sequencial este if representa a guarda opt
            return self.__resposta.ativar(percecao,intensidade)    #assim como no diagrama sequencial, é chamado o metodo activar da resposta devolvendo uma acao
