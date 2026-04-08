from ecr.resposta import Resposta
from sae import Rodar

'''
Resposta para evitar obstáculo 
Ao encontrar um obstaculo, na direçao actual, roda 90 graus para a direita
Esta rotação é feita sempre para o mesmo lado para não criar um comportamento de "ping-pong"
'''
class RespostaEvitar(Resposta):
    def ativar(self, percecao, intensidade):
        direcao_atual = percecao.direccao

        if percecao.contacto_obst(direcao_atual):
            rodada = direcao_atual.rodar()
            self._acao = Rodar(rodada)
            return super().ativar(percecao, intensidade)