class EstimuloObst():
    def __init__(self, direcao, intensidade = 1):
        self._direcao = direcao
        self.__intensidade = intensidade

    def detetar(self, percecao):
        if percecao.contacto_obst(self._direcao):  #o meu contacto_obstaculo retorna um bool, isto é, se houver contacto com o obstaculo, o valor é True
            return self.__intensidade #se houver contacto, devolve a intensidade ou seja 1
        else:
            return 0.0 #se não houver contacto, devolve 0