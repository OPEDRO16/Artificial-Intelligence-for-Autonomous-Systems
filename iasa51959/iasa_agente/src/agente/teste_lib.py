from agente.controlo_lib.mec_delib import MecDelib
from plan.plan_pee.planeador_pee import PlaneadorPEE
from sae.ambiente.ambiente import Ambiente
from sae.agente.transdutor import Transdutor #ligaçao entre o ambiente e o agente
from sae.defamb import DEF_AMB #definição do ambiente

from controlo_lib.modelo.modelo_mundo import ModeloMundo #modelo do mundo
from controlo_lib.modelo.estado_agente import EstadoAgente #estado do agente

def obter_percepcao():
    num_amb = 4
    ambiente = Ambiente(DEF_AMB[num_amb]) #cria instância do ambiente
    transdutor = Transdutor() #cria instância do transdutor
    transdutor.iniciar(ambiente) #liga o ambiente ao transdutor consegue prececionar e atuar sobre o ambiente
    return transdutor.percepcionar() #retorna a perceção do ambiente

def atualizar_modelo_mundo():
    '''
    Neste sistema de teste testamos:
    - se a atualização do modelo do mundo foi feita com sucesso, verificando se foi alterado
    - se o estado do agente foi atualizado corretamente, verificando a sua posição
    - se o número de estados do mundo é o esperado (671, 900 - numero de obstaculos)
    - se o número de operadores do mundo é o esperado (4)
    - se o elemento do estado do agente na posiçao (28, 9) é o esperado (ALVO)
    '''

    #sistema de teste do python
    """
    Teste de actualizacao do modelo do mundo

    >>> modelo_mundo = atualizar_modelo_mundo()
    >>> modelo_mundo.alterado
    True

    >>> estado = modelo_mundo.obter_estado()
    >>> estado.posicao
    (0, 0)

    >>> estados = modelo_mundo.obter_estados()
    >>> len(estados)
    671

    >>> operadores = modelo_mundo.obter_operadores()
    >>> len(operadores)
    4

    >>> estado = EstadoAgente((28, 9))
    >>> modelo_mundo.obter_elemento(estado)
    <Elemento.ALVO: 'A'>
    """
    precepcao = obter_percepcao() #obtem a perceção do ambiente
    modelo_mundo = ModeloMundo() #cria instância do modelo do mundo
    modelo_mundo.atualizar(precepcao) #atualiza o modelo do mundo com a perceção
    return modelo_mundo #retorna o modelo do mundo atualizado

def gerar_objetivos():
    '''
    Neste sistema de teste testamos:
    - se o número de objetivos a atingir é o esperado (3), verificando tambem que o gerar objetivos está a funcionar
    '''

    #sistema de teste do python
    """
    >>> objetivos = gerar_objetivos()
    >>> len(objetivos)
    3
    """
    modelo_mundo = atualizar_modelo_mundo()
    mec_delib = MecDelib(modelo_mundo)
    return mec_delib.deliberar() #retorna os objetivos a atingir

def gerar_plano():
    '''
    Neste sistema de teste testamos:
    - se o plano a executar é o esperado, verificando a sua dimensão (37)
    '''

    #sistema de teste do python
    """
    >>> plano = gerar_plano()
    >>> plano.dimensao
    37
    """
    planeador = PlaneadorPEE() #cria instância do planeador
    modelo_mundo = atualizar_modelo_mundo() #atualiza o modelo do mundo
    objetivos = gerar_objetivos() #gera os objetivos a atingir
    return planeador.planear(modelo_mundo, objetivos) #retorna o plano a executar

#Execuçao do sistema de teste
#bateria de testes para o modelo do mundo 
if __name__ == "__main__":
    import doctest
    doctest.testmod()
    print("Teste de actualizacao do modelo do mundo terminado")