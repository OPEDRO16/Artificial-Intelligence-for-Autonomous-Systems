from .mec_util import MecUtil

"""
Modelo de Decisão de Markov (PDM)
Modelo de decisão estocástico, onde o ambiente é modelado como um conjunto de estados, ações e recompensas.
propriedade de Markov - todo o futuro depende apenas de um estado presente, se num problema
um estado presente precisar do passado não tamos numa propriedade de Markov

incerteza - o resultado da ação pode ser diferente do esperado, possibilidade de transições de estado não deterministas

Representaçao do mundo sob a forma de PDM:
S - estados q podem ocorrer
A(s) - Açoes q podem ser realizadas
T(s,a,s') - função de transição dado um estado s e uma ação a qual a probabilidade de passar para um próximo estado s'
R(s,a,s') - recompensa esperada quando s passa para s' através de ação a

"""
class PDM():
    def __init__(self, modelo, gama, delta_max):
        self.__modelo = modelo
        self.__mec_util = MecUtil(modelo, gama, delta_max)


    """
    politica ótima - a que escolhe a ação que maximiza a utilidade de açao
    politica dá a ação: arg max - ação que maximiza a expressao
    a utilidade dá o valor: max - valore que corresponde a ação que maximiza

    Politicas - estratégia de ação
    espécie de plano global so que enquanto um plano e um encadeamento de ações, a politica é uma função que diz para cada estado qual a ação a fazer (politica deterministica) 
    ou dado um estado e uma ação a politica diz a probabilidade [0,1] de realizar a ação (politica não determinística, probabilistica)
    Politica - função que indica para cada estado qual ação a fazer
    Politica é uma estratégia de ação que define a ação a realizar em cada estado
    """
    def politica(self, U):
        """Retorna uma politica"""
        S, A, util_acao = self.__modelo.S, self.__modelo.A, self.__mec_util.util_acao #variaveis explicativas de forma a tornar o código mais legível, queremos os metodos, nao executar os mesmos logo não colocamos os parenteses
        # dicionario que associa a cada estado s uma ação pi[s] que maximiza a utilidade da ação
        pi = {} #alteraçao desde a ultima entrega, agora é um dicionario que começa vazio, antes era um dicionario com todos os estados e ações possiveis
        for s in S():
            if A(s): #verifica se existem açoes possiveis
                #aqui sim atribui a pi[s] a ação que maximiza a utilidade da ação (correção desde a ultima entrega)
                pi[s] = max(A(s), key = lambda a: util_acao(s,a,U)) #Conjunto de açoes possiveis no estado s, devolve a acao que maximiza a utilidade da açao
        return pi #Desde a ultima entrega foi alterado, faltava o return

    def resolver(self):
        """
        retorna um tuplo (utilidade,politica)
        permite resolver o PDM, ou seja, calcular a utilidade de cada estado e a politica associada
        """
        U = self.__mec_util.utilidade()
        pi = self.politica(U)
        return (U, pi)