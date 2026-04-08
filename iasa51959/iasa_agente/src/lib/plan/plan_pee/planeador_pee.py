from pee.melhor_prim.procura_AA import procuraAA
from plan.plan_pee.mod_prob.heur_dist import HeurDist
from plan.plan_pee.mod_prob.problema_plan import ProblemaPlan
from plan.plan_pee.plano_pee import PlanoPEE
from plan.planeador import Planeador


class PlaneadorPEE(Planeador):
    def __init__(self):
        self.__mec_pee = procuraAA()

    
    def planear(self, modelo_plan, objetivos):
        """retorna um PlanoPEE"""
        #obter o estado final, primeiro objetivo da lista
        estado_final = objetivos[0]
        #criar o problema passando o modelo e o estado final
        problema = ProblemaPlan(modelo_plan, estado_final)
        #instanciar a heuristica com o estado final
        euristica = HeurDist(estado_final)
        #sob o mecanimso de procura, invocar o método procurar obtendo uma solução
        solucao = self.__mec_pee.procurar(problema, euristica)
        #usando a solução, criar o PlanoPEE
        return PlanoPEE(solucao)