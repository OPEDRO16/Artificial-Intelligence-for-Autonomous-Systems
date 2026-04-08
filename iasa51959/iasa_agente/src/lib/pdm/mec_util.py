class MecUtil():
    def __init__(self,modelo,gama,delta_max):
        self.__modelo = modelo
        self.__delta_max = delta_max
        self.__gama = gama


    """
    A utilidade de um determinado estado num determinado tempo é o valor esperado da recompensa imediata mais gama * a utilidade apartir dai
    Utilidade otima - utilizade de açao com valor maximo
    Serve como um meio para calcular a politica
    """
    def utilidade(self):
        """Retorna a utilidade de um estado"""
        S,A = self.__modelo.S, self.__modelo.A #forma de tornar o codigo mais legivel, queremos os metodos, nao executar os mesmos logo não colocamos os parenteses
        #iniciamos por colocar a utilidade de todos os estados a 0
        U = {s:0 for s in S()} #dicionario que associa a cada estado o valor 0 à utilidade para cada estado s do conjunto S, gerador/compreension
        #ciclo do while, em python não existe do while, logo fazemos um ciclo while e a condição é complementar à do do while
        while True:
            Uant = U.copy() #produz uma cópia superficial do dicionario U, ou seja, copia as referencias dos elementos do dicionario
            delta = 0 #delta é a diferença entre a utilidade atual e a utilidade anterior, inicialmente é 0
            for s in S():
                U[s] = max([self.util_acao(s,a,Uant) for a in A(s)],default=0) # gerar utilidade da açao para cada açao, por omissão o valor é 0
                delta = max(delta,abs(U[s]-Uant[s])) #maximo entre o valor absoluto da diferença entre a utilidade do estado s e a utilidade anterior do estado s
            if delta <= self.__delta_max: #a condiçao tem de ser complementar a do slide pois em python nao existe do while
                break
        return U
        #desde a ultima entrega foi alterado, apenas fazia uma iteração e não um ciclo até a condição ser satisfeita


    """
    s:S
    a:A(s)
    """
    def util_acao(self,s,a,U):
        T,R,suc = self.__modelo.T, self.__modelo.R,self.__modelo.suc #forma de tornar o codigo mais legivel, queremos os metodos, nao executar os mesmos logo não colocamos os parenteses
        return sum(T(s,a,sn)*(R(s,a,sn)+self.__gama*U[sn]) for sn in suc(s,a)) #traduçao direta da expressao matematica do slide