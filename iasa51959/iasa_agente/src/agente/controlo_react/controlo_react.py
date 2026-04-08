class ControloReact():
    '''
    o controlo reativo de um agente reativo é onde, dado um conjunto de perceções, o agente escolhe a ação apropriada.
    Como a definiçao de uma agente reativo é um agente que escolhe a ação apropriada com base nas perceções atuais
    o seu controlo é o que realiza o seu processamento interno aplicando a sua inteligencia
    '''
    def __init__(self, comportamento):
        self.__comportamento = comportamento

    '''
    O método processar recebe uma perceção e devolve uma ação.
    ativa o comportamento do agente deacordo com a perceção
    '''
    def processar(self, percecao): 
        #print(self.__comportamento.ativar(percecao))
        return self.__comportamento.ativar(percecao)