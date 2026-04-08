from mod.estado import Estado

class EstadoAgente(Estado):
    def __init__(self, posicao):
        self.__posicao = posicao

    '''
    retorna o hash da posicao do agente isto é, o id do estado um valor unico
    '''
    def id_valor(self):
        return hash(self.__posicao)
    
    @property
    def posicao(self):
        return self.__posicao
