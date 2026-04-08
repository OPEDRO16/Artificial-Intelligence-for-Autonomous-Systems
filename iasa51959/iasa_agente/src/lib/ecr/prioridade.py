from .comport_comp import ComportComp


'''
retorna a açao mais prioritaria da lista de açoes
seleçao por prioridade composta, ou seja, a açao com maior prioridade é a selecionada
'''
class Prioridade(ComportComp):

    def selecionar_acao(self, acoes):
        return max(acoes, key = lambda acao: acao.prioridade) #retorna a açao com a maior prioridade da lista de açoes, key é a chave de avaliaçao dada por uma funçao lambda que retorna a prioridade de cada açao

    '''
    forma inicialmente feita por mim
    def seleccionar_accao(self, accoes):
        acao_prioritaria = None
        for acao in accoes:
            if acao_prioritaria is None or acao_prioritaria.prioridade < acao.prioridade:
                acao_prioritaria = acao
        return acao_prioritaria
    
    forma alternativa de fazer o mesmo que o metodo acima pelo professor:
    def seleccionar_accao(self, accoes):
        prioridade_atual = -float("inf")
        accao_maior_prioridade = None
        for acao in accoes:
            if acao.prioridade > prioridade_atual:
                prioridade_atual = acao.prioridade
                accao_maior_prioridade = acao
        return accao_maior_prioridade
    '''