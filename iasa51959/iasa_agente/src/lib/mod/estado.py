from abc import ABC, abstractmethod
'''representa uma configuraçao na resoluçao de um problema'''
class Estado(ABC):

    @abstractmethod
    def id_valor(self):
        '''retorna um int de identificação do estado, isto é cada estado tem uma identificação única'''

    def __hash__(self):
        return self.id_valor()
    
    def __eq__(self, outro):
        '''
        verifica se dois estados são iguais de acordo com a funçao hash
        Quando o hash é alterado, normalmente, a função de comparação também é alterada.
        É importante verificar se o outro objeto é do mesmo tipo antes de comparar os hashes.
        Isso evita que um objeto de tipo diferente cause um erro de comparação porque podem ter o mesmo hash sendo de tipos diferentes.
        Como dito na aula, o return False é redundante porque o Python já retorna False se o retorno for o de omissão None.
        '''
        if isinstance(outro, Estado):
            return self.__hash__() == outro.__hash__()
        return False