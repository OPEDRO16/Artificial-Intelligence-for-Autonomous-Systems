from agente.controlo_lib.modelo.estado_agente import EstadoAgente
from mod.operador import Operador
from sae.agente.accao import Accao
import math

'''representa uma movimentaçao num espaço 2D'''
class OperadorMover(Operador):
    def __init__(self, modelo_mundo, direcao):
        #necessita do modelo do mundo para ir procurar informaçao que não tem no estado
        self.__modelo_mundo = modelo_mundo
        self.__direcao = direcao
        self.__ang = direcao.value
        self.__acao = Accao(direcao)

    @property
    def ang(self):
        '''retorna um double que representa o angulo do operador'''
        return self.__ang

    @property
    def acao(self):
        '''retorna uma acao que representa o operador'''
        return self.__acao

    def aplicar(self, estado):
        '''
        Fazer a transformaçao que corresponde ao operador no dominio do problema
        faz a alteraçao do estado, fazendo uma translaçao na direcçao do novo estado
        NOTA: na SAE, as coordenadas do Y são invertidas
        '''
        nova_pos = self.__translacao(estado.posicao, self.__acao.passo, self.__ang)
        novo_estado = EstadoAgente(nova_pos)
        #verifica se o novo estado existe no mundo (valido)
        if novo_estado in self.__modelo_mundo:
            #se o novo estado for valido, retorna o novo estado
            return novo_estado
    
    def custo(self, estado, estado_sucessor):
        '''retorna o custo da aplicacao do operador no estado passado como parametro double, valor minimo = 1'''
        custo_min = 1
        return max(custo_min, math.dist(estado.posicao, estado_sucessor.posicao))
    
    '''gera uma nova posiçao'''
    def __translacao(self,posicao,dist_desloc,ang_desloc):
        #desestruturaçao de objetos:
        posx, posy = posicao
        dx = round(dist_desloc * math.cos(ang_desloc))
        #NOTA: na SAE, as coordenadas do Y são invertidas
        dy = -round(dist_desloc * math.sin(ang_desloc))
        #nova posiçao do agente
        nova_pos = (posx + dx, posy + dy)
        return nova_pos    