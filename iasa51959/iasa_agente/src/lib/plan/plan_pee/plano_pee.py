from plan.plano import Plano

'''Procura em espaco de estados'''
class PlanoPEE(Plano):

    def __init__(self, solucao):
        self.__solucao = solucao
        self.__passos = [passo for passo in solucao]

    @property
    def dimensao(self):
        return len(self.__passos)

    def obter_accao(self, estado):
        #conversao automatica para booleano
        #verifica se a lista de passos tem elementos
        if self.__passos:
            passo = self.__passos.pop(0)
            #verifica se o passo é igual ao estado passado
            if passo.estado == estado:
                return passo.operador

    def mostrar(self, vista):
        #apenas mostra se houver passos para mostrar
        #conversao automatica para booleano, como é uma lista, se a lista for vazia or None, devolve False
        if self.__passos:
            for passo in self.__passos:
                vista.mostrar_vector(passo.estado.posicao, passo.operador.ang)