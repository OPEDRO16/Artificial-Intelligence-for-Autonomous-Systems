from pee.mec_proc.passo_solucao import PassoSolucao


class Solucao:

    '''
    Solução de um problema.
    Uma solução é composta por um conjunto de passos que representam a evolução do agente no ambiente até um objetivo.
    Cada passo é representado por um nó que contém informações sobre o estado do agente, o custo e a dimensão da solução.
    O custo total da solução é a soma dos custos de cada passo.
    '''
    def __init__(self, no_final):
        self.__no_final = no_final
        no = no_final
        self.__passos = []
        #se for none é converitdo para False
        while no.antecessor:  
            passo = PassoSolucao(no.antecessor.estado, no.operador) #o estado esta no no antecessor
            self.__passos.insert(0, passo)
            no = no.antecessor

    #classes iteraveis tem de ter um método __iter__ que devolve um iterador
    def __iter__(self):
        #função iter() cria automaticamente um iterador 
        return iter(self.__passos)
    
    #para tornar uma classe indexavel tem de ter um método __getitem__ que devolve o elemento na posição i
    def __getitem__(self, index):
        return self.__passos[index]

    #propriedades privadas sao propriedades cujo valor é calculado em tempo de execuçao e não em atributos
    @property
    def dimensao(self):
        return self.__no_final.profundidade #a profundidade do nó final é a dimensão da solução
    
    @property
    def custo(self):
        return self.__no_final.custo #o custo do nó final é o custo da solução pois o custo de cada nó é o acumulado