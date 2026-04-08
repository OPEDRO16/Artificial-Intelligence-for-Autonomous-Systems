from abc import ABC, abstractmethod

class Problema(ABC):

    '''
    O assert garante que o problema tem pelo menos um operador definido.
    Garante a restriçao de 1 ou mais operadores dado no diagrama
    '''
    def __init__(self, estado_inicial, operadores):
        self.__estado_inicial = estado_inicial        
        assert len(operadores) >= 1, "O problema deve ter pelo menos um operador definido"
        self.__operadores = operadores


    '''
    O método objetivo é um método abstrato que deve ser implementado pelas subclasses.
    Este é abstrato pois para diferentes problemas, objetivos podem ser diferentes.
    '''
    @abstractmethod
    def objetivo(self, estado):
        """Verifica se o estado é o estado objetivo retornando um booleano"""


    '''
    propriedades read only, não podem ser alteradas fora da classe, apenas lidas
    as propriedades operadores e estado_inicial que deviam ser publicas são privadas interiormente mas para o exterior são publicas,
    ou seja, podem ser lidas fora da classe, mas não alteradas

    '''
    @property
    def estado_inicial(self):
        return self.__estado_inicial
    
    @property
    def operadores(self):
        return self.__operadores