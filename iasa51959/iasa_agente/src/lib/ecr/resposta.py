class Resposta:
    def __init__(self,acao):
        self._acao = acao #acao é protected logo a variavel possui 1 underline antes do nome   

    """
    #valor por omiçao de intensidade é 0, meio que um polimorfismo, sao sempre os ultimos parametros, alem disso, ao ser chamado, um método que tenha 2 variáveis com valores por omiçao podem ser dados a funçao por ordem a escolha indicando qual o valor que se quer mudar (ex: metodo_ex(4, familias=2, amigos=3) ou metodo_ex(4, amigos=3, familias=2))
    """
    def ativar(self,percecao,intensidade=0): 
        if percecao is not None:
            self._acao.prioridade = intensidade #a prioridade da açao é igual a intensidade
            return self._acao