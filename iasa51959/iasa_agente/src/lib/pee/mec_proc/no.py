class No:

    '''
    atributos estáticos -> atributos da classe e não da instancia
    não se acede com o self, mas sim com a classe No
    se aceder com o self, acede-se ao atributo da instancia e não da classe
    '''
    nos_criados = 0 # Contador de nós criados
    nos_eliminados = 0 # Contador de nós eliminados
    nos_em_memoria = 0

    '''
    se o antecessor for None, a profundidade é 0 pois é o primeiro nó (raiz), se não for, a profundidade é a do antecessor + 1
    Como no python não podemos ter dois métodos com o mesmo nome, os dois contrutores limitam-se a 1 tendo
    o operador e antecessor opcionais e o custo 0.0 por defeito.
    '''
    def __init__(self, estado, operador = None, antecessor = None, custo = 0.0):
        if antecessor is None:
            No.nos_criados = 0
            No.nos_eliminados = 0
            No.nos_em_memoria = 0
            self.__profundidade = 0
        else:
            self.__profundidade = antecessor.profundidade + 1
        self.__estado = estado
        self.__operador = operador
        self.__antecessor = antecessor
        self.__custo = custo
        #self.__profundidade = antecessor.profundidade + 1 if antecessor is not None else 0
        self.__prioridade = None # A prioridade é definida na classe que herda de No, ou seja, na fronteira

        No.nos_criados += 1 # Incrementa o contador de nós criados
        nos_em_memoria_momento = No.nos_criados - No.nos_eliminados
        if nos_em_memoria_momento > No.nos_em_memoria:
            No.nos_em_memoria = nos_em_memoria_momento

    def __lt__(self, outro_no):
        '''
        Método que define a comparação entre dois nós. A comparação é feita pela prioridade.
        '''
        return self.__prioridade < outro_no.prioridade

    '''
    Propriedade read and write, ou seja, podem ser lidas e alteradas.
    '''
    @property
    def prioridade(self):
        return self.__prioridade
    
    @prioridade.setter
    def prioridade(self, valor):
        self.__prioridade = valor

    '''
    Propriedades read only, ou seja, só podem ser lidas e não alteradas.
    '''
    @property
    def profundidade(self):
        return self.__profundidade
    
    @property
    def custo(self):
        return self.__custo
    
    @property
    def estado(self):
        return self.__estado
    
    @property
    def operador(self):
        return self.__operador
    
    @property
    def antecessor(self):
        return self.__antecessor
    
    '''destrutor, complementar do construtor'''
    def __del__(self):
        '''
        Método que é chamado quando o objeto é destruído. Decrementa o contador de nós criados.
        '''
        No.nos_eliminados += 1 # incrementa o contador de nós eliminados