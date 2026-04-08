from .comport_comp import ComportComp
#esta classe hierarquia não possui contrutor pois utiliza o contrutor da classe Comportamento_Composto
'''
retorna a primeira açao da lista de açoes sendo uma seleçao de açao por hierarquia,
ou seja, a primeira açao da lista é a mais prioritaria porque a prioridade é fixa.
'''
class Hierarquia(ComportComp):
    def selecionar_acao(self, acoes):
        return acoes[0]