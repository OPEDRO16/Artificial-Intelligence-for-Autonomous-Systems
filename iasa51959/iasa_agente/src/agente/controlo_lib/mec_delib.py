from sae import Elemento


class MecDelib():
    '''
    Raciocinio sobre os fins
    '''
    def __init__(self, modelo_mundo):
        self.__modelo_mundo = modelo_mundo
        self.__estado_inicial = None

    def deliberar(self):
        '''
        Delibera os objetivos a atingir e retorna a lista dos mesmos caso estes existam
        '''
        objetivos = self.__gerar_objetivos()

        if self.__estado_inicial is None:
            self.__estado_inicial = self.__modelo_mundo.obter_estado()

        if objetivos:
            return self.__selecionar_objetivos(objetivos)
        else:
            # se não existirem objetivos, adiciona a posição inicial como último objetivo
            return [self.__estado_inicial]

    def __gerar_objetivos(self):
        '''
        Gera os objetivos a atingir e retorna a lista dos mesmos
        mecanismo de geradores, indicamos o elemento constituinte da lista (estados), para cada estado de todos os estados do mundo
        se o elemento do estado for um alvo
        '''
        return [estado for estado in self.__modelo_mundo.obter_estados() if self.__modelo_mundo.obter_elemento(estado) == Elemento.ALVO]

    def __selecionar_objetivos(self, objetivos):
        '''
        gerar os objetivos ordenados por distancia e retorna a lista dos mesmos ordenados
        inclui a posição inicial como último objetivo para retorno
        '''
        objetivos.sort(key=self.__modelo_mundo.distancia)
        return objetivos