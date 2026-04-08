from mod.estado import Estado

class EstadoContagem(Estado):
    def __init__(self, valor):
        #self.__valor = valor
        self.__valor = valor

    def id_valor(self):
        return self.valor
    
    '''
    Estados sao objetos imutaveis, logo não podem ser alterados
    Sendo assim o valor é readOnly
    '''

    @property
    def valor(self):
        return self.__valor
    