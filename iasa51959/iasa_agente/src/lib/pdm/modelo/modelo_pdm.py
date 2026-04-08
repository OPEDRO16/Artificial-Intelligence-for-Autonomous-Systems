from abc import ABC, abstractmethod

"""
s:S
a:A(s)
sn:S
"""

class ModeloPdm(ABC):

    @abstractmethod
    def S(self):
        """lista de estados que podem occorrer"""

    @abstractmethod
    def A(self,s):
        """lista de acções possiveis no estado s"""

    @abstractmethod
    def T(self,s,a,sn):
        """função de transição dado um estado e uma ação qual a probabilidade de passar para um próximo estado"""

    @abstractmethod
    def R(self,s,a,sn):
        """recompensa esperada quando s passa para s' através de ação a"""

    @abstractmethod
    def suc(s,a):
        """"""""