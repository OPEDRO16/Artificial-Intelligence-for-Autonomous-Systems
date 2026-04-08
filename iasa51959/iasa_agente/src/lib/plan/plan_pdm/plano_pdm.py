from plan.plano import Plano

"funciona com base na utilidade e na política de decisão"
class PlanoPDM(Plano):
    def __init__(self, utilidade, politica):
        self.__utilidade = utilidade
        self.__politica = politica

    def obter_accao(self, estado):
        if self.__politica:
            return self.__politica.get(estado)

    def mostrar(self, vista):
        if self.__politica:
            #mostrar a utilidade, isto pq existindo politica, de certeza existe utilidade
            for estado, valor in self.__utilidade.items():   #tuplo implicito, pq o método items() retorna uma lista com tuplos (chave,valor)
                vista.mostrar_valor_posicao(estado.posicao, valor)
            #mostrar a politica
            for estado, acao in self.__politica.items():
                vista.mostrar_vector(estado.posicao, acao.ang)
                
