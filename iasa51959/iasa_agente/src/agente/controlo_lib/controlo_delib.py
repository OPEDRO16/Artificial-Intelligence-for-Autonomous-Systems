from agente.controlo_lib.mec_delib import MecDelib
from agente.controlo_lib.modelo.modelo_mundo import ModeloMundo

"""
Classe para controle deliberativo.
O controle deliberativo é um tipo de controle que envolve a tomada de decisões conscientes e racionais.
A tomada de decisão possui os seguintes passos:
1. Observar o mundo (perceção)
2. Atualizar o mundo (assimilação)
3. Reconsiderar a decisão (reconsideração)
 3.1 deliberar gerando objetivos 
 3.2 planear como atingir os objetivos (planeamento)
4. Executar a ação (execução)

"""
class ControloDelib():
   
    def __init__(self, planeador):
        self.__modelo_mundo = ModeloMundo()
        self.__mec_delib = MecDelib(self.__modelo_mundo)
        self.__planeador = planeador # o planeador determina planos para atingir os objetivos
        self.__objetivos = None
        self.__plano = None
        self.__posicao_inicial = None

    def processar(self, percecao):
        '''
        realiza a tomada de decisão do agente
        1. Observar o mundo (perceção)
        2. Atualizar o mundo (assimilação)
        3. Reconsiderar a decisão (reconsideração)
          3.1 deliberar gerando objetivos 
          3.2 planear como atingir os objetivos
        4. Executar a ação (execução)
        '''
        #2
        self.__assimilar(percecao)
        #3
        if self.__reconsiderar():
            #3.1
            self.__deliberar()
            #3.2
            self.__planear()
        #4
        return self.__executar()

    def __assimilar(self, percecao):
        '''
        sobre o modelo do mundo atualizar com a perceção
        altera o modelo do mundo para refletir a perceção recebida
        2.
        '''
        self.__modelo_mundo.atualizar(percecao)


    def __reconsiderar(self):
        """
        Retorna um bool indicando se o agente deve reconsiderar a sua decisão.
        retorna verdade se o modelo do mundo foi alterado ou se não existe plano
        3.
        """
        return ((self.__modelo_mundo.alterado) or (self.__plano is None))

    def __deliberar(self):
        """
        Delibera os objetivos a atingir 
        3.1
        """
        self.__objetivos = self.__mec_delib.deliberar()

    def __planear(self):
        """
        Planeia a ação
        se ecistirem objetivos, atualiza o plano com o planeador
        3.2
        """
        if self.__objetivos:
            self.__plano = self.__planeador.planear(self.__modelo_mundo, self.__objetivos)
        else:
            self.__plano = None

    def __executar(self):
        """
        Retorna a ação a executar
        4.
        """
        if self.__plano:
            estado = self.__modelo_mundo.obter_estado()
            operador = self.__plano.obter_accao(estado)
            if operador:
                return operador.acao
            else:
                self.__plano = None

    '''
    o método é publico (definido em aula, diferente do diagrama)
    '''
    def mostrar(self, vista):
        vista.limpar()
        self.__modelo_mundo.mostrar(vista)
        if self.__plano:
            self.__plano.mostrar(vista)
        if self.__objetivos:
            for objetivo in self.__objetivos:
                vista.marcar_posicao(objetivo.posicao)
        