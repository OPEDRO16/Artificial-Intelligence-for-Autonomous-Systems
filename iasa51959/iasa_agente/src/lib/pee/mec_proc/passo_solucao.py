from dataclasses import dataclass
from mod.estado import Estado
from mod.operador import Operador

'''
Propriedades que são readWrite, ou seja, podem ser lidas e alteradas.
Isto porque a dataclass gera automaticamente o contrutor alem de getters e setters para cada atributo definido na classe.
'''
@dataclass
class PassoSolucao:
    '''
    indicam, em cada estado o que o sistema deve fazer
    '''
    estado: Estado
    operador: Operador