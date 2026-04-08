from pdm.modelo.modelo_pdm import ModeloPdm
from plan.modelo.modelo_plan import ModeloPlan


class ModeloPDMPlan(ModeloPlan,ModeloPdm):
    "Funciona como uma caixa, que em si não tem funcionalidade mas sim encaminhamento de ligações"
    "Recebe um modelo_plan e os objetivos e com base nessa informaçao disponibliza no formato ModeloPlan (planeador) e no formato ModeloPdm"
    "Define-se como encapsulador"

    def __init__(self,modelo_plan,objetivos,rmax = 1000):
        self.__modelo_plan = modelo_plan
        self.__objetivos = objetivos
        self.__rmax = rmax
        "Gerar as transiçoes estado possiveis"
        self.__transicoes = {}
        for s in self.obter_estados():
            for a in self.obter_operadores():
                sn = a.aplicar(s)
                if sn:
                    self.__transicoes[(s,a)] = sn

    def obter_estado(self):
        return self.__modelo_plan.obter_estado()

    def obter_estados(self):
        return self.__modelo_plan.obter_estados()

    def obter_operadores(self):
        return self.__modelo_plan.obter_operadores()
    
    def S(self):
        "Para evitar redundancia utilizamos os métodos previamente concebidos"
        return self.obter_estados()
    
    def A(self,s):
        "retorna conjunto de operadores se o estado não for um estado final, se for, retorna lista vazia"
        return self.obter_operadores() if s not in self.__objetivos else []

    def T(self,s,a,sn):
        """
        sendo um modelo deterministico, se a transição existir a probabilidade de transição é 1, caso contrário é 0
        sabemos que a transiçao existe se existir uma chave no dicionario de transições com os valores passados como argumento no método
        nao ha necessidade de verificar se sn é um estado, visto que o modelo já foi construído com base nos estados possiveis
        """
        sn = self.__transicoes.get((s,a))  #obtemos o estado sucessor sn, se não existir, sn será None, nunca esqueçer de colocar a tupla (s,a) entre parênteses, visto que se não colocarmos funciona de forma errada e é difcil de detetar
        return 1 if sn is not None else 0  #situaçao mais robusta, neste caso como sabemos que s é um estado bastava colocar if sn mas imaginando que s podia ser por exemplo um inteiro temos de verificar se sn é None ou não

    def R(self,s,a,sn):
        """
        retorna rmax se o estado sucessor sn for um dos objetivos, caso contrário retorna 0
        Recompensa é sempre imediata, n depende do tempo
        isto é o gama (representa efeito da perda de oportunidade) não é utilizado aqui e sim na utilidade onde existe influencia temporal
        """
        if sn in self.__objetivos:
            return self.__rmax
        else:
            return 0
    
    def suc(self,s,a):
        """
        retorna a lista de estados sucessores possíveis para um determinado estado s e ação a
        se for um modelo deterministico, apenas existe um estado sucessor possível, caso contrario poderia retornar uma lista com vários estados sucessores possíveis
        """
        sn = self.__transicoes.get((s,a))  #obtemos o estado sucessor sn, se não existir, sn será None, nunca esqueçer de colocar a tupla (s,a) entre parênteses, visto que se não colocarmos funciona de forma errada e é difcil de detetar
        return [sn] if sn is not None else [] #se não existir a transição, devolve uma lista vazia, se existir devolve o estado sucessor, não podemos retornar none pois resultaria em erros noutros métodos que admitem None como um estado


