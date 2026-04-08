#imports extensos pois são necessários para o funcionamento do teste como executavel
from lib.pdm.modelo.modelo_pdm import ModeloPdm
from lib.pdm.pdm import PDM


class ModeloAmbiente7x1(ModeloPdm):
    
    """
    s:S
    a:A(s)
    sn:S
    """

    def __init__(self):
        self.__S = [1,2,3,4,5,6,7] #estado possiveis
        self.__A = ['<','>'] #acções que podem ser realizadas, menor representa a acção de mover para a esquerda e maior representa a acção de mover para a direita
        
        '''
        (s,a,sn) -> s : S (estado atual), a : A(s) (açao), sn : S (estado seguinte)
        no estado 1 e 7 não existem opçoes de mover para a esquerda ou direita isto porque sao estados terminais
        probabilidade de transição dado um estado e uma ação qual a probabilidade de passar para um determinado proximo estado
        neste caso é um modelo deterministico, ou seja, a probabilidade de transição é 1 para o estado sucessor e 0 para os outros estados
        '''
        self.__T = {(1,'<',1): 0, 
                    (1,'>',2): 0,
                    (2,'<',1): 1,
                    (2,'>',3): 1,
                    (3,'<',2): 1,
                    (3,'>',4): 1,
                    (4,'<',3): 1,
                    (4,'>',5): 1,
                    (5,'<',4): 1,
                    (5,'>',6): 1,
                    (6,'<',5): 1,
                    (6,'>',7): 1,
                    (7,'<',6): 0,
                    (7,'>',7): 0}
        '''
        recompensa esperada quando s passa para s' através de ação a
        a recompensa esperada é 0 para todos os estados menos para a transiçao do estado 6 para o 7 e 2 para 1 que são os estados terminais (1,7)
        (s,a,sn) -> s : S (estado atual), a : A(s) (açao), sn : S (estado seguinte)
        neste caso, como o objetivo é chegar ao estado 7, a recompensa é 1 quando se passa do estado 6 para o 7 e -1 quando se passa do estado 2 para o 1
        '''
        self.__R = {(1,'<',1): 0, 
                    (1,'>',2): 0,
                    (2,'<',1): -1,
                    (2,'>',3): 0,
                    (3,'<',2): 0,
                    (3,'>',4): 0,
                    (4,'<',3): 0,
                    (4,'>',5): 0,
                    (5,'<',4): 0,
                    (5,'>',6): 0,
                    (6,'<',5): 0,
                    (6,'>',7): 1,
                    (7,'<',6): 0,
                    (7,'>',7): 0}
        """
        recompensa é instantanea:
        - pode estar associada ao estado (tas no estado tens recompensa)
        - pode estar associada ao estado e ação  (tas no estado e realizas uma açao tens recompensa)
        - pode estar associada ao estado e ação e próximo estado  (tas no estado e realizas uma ação e vais para um determinado estado tens recompensa) *utilizado aqui*

        """

        #dicionario cuja chave é um tuplo (s,a) e o valor é o estado sucessor sn tal que o estado a açao e o estado seguinte é uma chave do dicionario T (transições)
        self.__transicoes = {(s,a) : sn for (s,a,sn) in self.__T if s not in [1,7]} #não existem transições para os estados terminais 1 e 7      
        
    def S(self):
        """
        Retorna a lista de estados possiveis
        """
        return self.__S

    def A(self,s):
        """
        Retorna a lista de acções possiveis no estado s
        """
        #as duas açoes são validas independentemente do estado neste problema
        return self.__A if s not in [1,7] else [] #se o estado for 1 ou 7 não existem ações possiveis porque sao estados finais, logo devolve uma lista vazia

    def T(self,s,a,sn):
        """
        Retorna a probabilidade de transição dado um estado e uma ação qual a probabilidade de passar para um determinado proximo estado
        """
        return self.__T[(s,a,sn)]

    def R(self,s,a,sn):
        """
        Retorna a recompensa esperada quando s passa para sn através de ação a
        """
        return self.__R[(s,a,sn)]

    def suc(self,s,a):
        """
        diz para um determinado estado "s" e ação "a" quais os estados sucessores possíveis
        se for um modelo deterministico, apenas existe um estado sucessor possível
        se for um modelo não deterministico, existem vários estados sucessores possíveis
        """ 
        #vai ao dicionario de transiçoes buscar o sucessor do estado s e ação a
        sn = self.__transicoes.get((s,a)) #método get que por omissão devolve None se a chave não existir
        return [sn] if sn else [] #se existir devolve uma lista com o estado sucessor, se não existir devolve uma lista vazia
    
        '''outra forma de fazer, mas não é necessário (inicialmente realizada por mim assim) posteriormente alterada para a forma acima após sugestão do professor
        if (s,a) in self.__transicoes:
            sucessor = self.__transicoes[(s,a)] #se existir transição, devolve o estado sucessor
            #se não existir transição, não é uma anomalia, é porque não existem estados sucessores possíveis
        else:
            sucessor = []
        return sucessor
        '''


# Teste do modelo
if __name__ == "__main__":
    modelo_pdm = ModeloAmbiente7x1()
    pdm = PDM(modelo_pdm, gama = 0.5, delta_max = 0.0)
    utilidade, politica = pdm.resolver()
    print("Utilidade: ", utilidade)
    print("Política: ", politica)
# O teste do modelo imprime a utilidade e a política ótima para o ambiente 7x1