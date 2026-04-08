#import sys
#print("...")
#print (sys.path)
#print("...")

from agente.agente_delib import AgenteDelib
from agente.agente_delib_pdm import AgenteDelibPDM
from agente.agente_react import AgenteReact
from sae import Simulador

# Iniciar agente reativo e simulador com o 1º ambiente (mapa 1) e o agente reativo
#agente = AgenteReact()
#simulador = Simulador(1,agente)
#simulador.executar()

# Iniciar agente deliberativo e simulador com o 4º ambiente (mapa 4) e o agente deliberativo
#agenteDelib = AgenteDelib()
#simulador = Simulador(4, agenteDelib, vista_modelo=True)
#simulador.executar()

# Iniciar agente deliberativoPDM e simulador com o 4º ambiente (mapa 3) e o agente deliberativo pdm
agenteDelibPdm = AgenteDelibPDM()
simulador = Simulador(4, agenteDelibPdm, vista_modelo=True)
simulador.executar()
