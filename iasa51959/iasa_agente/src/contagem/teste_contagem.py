from contagem.heuristica_contagem import HeuristicaContagem
from contagem.modelo.problema_contagem import ProblemaContagem
from pee.larg.procura_largura import ProcuraLargura
from pee.melhor_prim.procura_AA import procuraAA
from pee.melhor_prim.procura_custoUnif import ProcuraCustoUnif
from pee.melhor_prim.procura_sofrega import procuraSofrega
from pee.prof.procura_prof_iter import ProcuraProfundidadeIterativa
from pee.prof.procura_prof_lim import ProcuraProfLim
from pee.prof.procura_profundidade import ProcuraProfundidade

#CORRIGIR OS NOS, continuo sem entender o porque de os nos processados e em memoria darem sempre o mesmo valor em todas as procuras(valores errados)

valor_inicial = 0 #valor inicial do problema
incrementos = [1,2,-1] #incrementos possíveis
valor_final = 9 #valor objetivo

problemaContagem = ProblemaContagem(valor_inicial, incrementos, valor_final)

mecanismo_larg = ProcuraLargura()
solucaoLarg = mecanismo_larg.procurar(problemaContagem)

#mecanismo_prof = ProcuraProfundidade()
#solucaoProf = mecanismo_prof.procurar(problemaContagem)

mecanismo_prof_lim = ProcuraProfLim(5)
solucaoProfLim = mecanismo_prof_lim.procurar(problemaContagem)

mecanismo_prof_lim_iter = ProcuraProfundidadeIterativa(5)
solucaoProfLimIter = mecanismo_prof_lim_iter.procurar(problemaContagem)

mecanismo_proc_custo_unif = ProcuraCustoUnif()
solucaoProcCustoUnif = mecanismo_proc_custo_unif.procurar(problemaContagem)

heuristica = HeuristicaContagem(valor_final)

mecanismo_proc_AA = procuraAA()
solucaoProcAA = mecanismo_proc_AA.procurar(problemaContagem, heuristica)

mecanismo_proc_Sof = procuraSofrega()
solucaoProcSof = mecanismo_proc_Sof.procurar(problemaContagem, heuristica)


'''
Dimensao = 3 
Custo = 187
Mantem poucos nós em memoria, mas processa muitos nós.
'''
print("Solução por Largura:")
if solucaoLarg:
    print(f"Dimensao: {solucaoLarg.dimensao}")
    print(f"Custo: {solucaoLarg.custo}")
    print(f"NOS Processados: {mecanismo_larg.nos_processados}")
    print(f"NOS em Memoria: {mecanismo_larg.nos_em_memoria}")
    print(f"Passos: ")
    for passo in solucaoLarg:
        print(f"Estado: {passo.estado.valor}")
        print(f"Operador: {passo.operador.incremento}")
print("")


'''
Dimensao = 3 
Custo = 243
Mantem muitos nós em memoria, mas processa poucos nós.

print("Solução por Profundidade:")
if solucaoProf:
    print(f"Dimensao: {solucaoProf.dimensao}")
    print(f"Custo: {solucaoProf.custo}")
    print(f"Passos: ")
    for passo in solucaoProf:
        print(f"Estado: {passo.estado.valor}")
        print(f"Operador: {passo.operador.incremento}")
    print(f"NOS Processados: {mecanismo_prof.nos_processados}")
    print(f"NOS em Memoria: {mecanismo_prof.nos_em_memoria}")
print("")
'''

print("Solução por Profundidade Limitada:")
if solucaoProfLim:
    print(f"Dimensao: {solucaoProfLim.dimensao}")
    print(f"Custo: {solucaoProfLim.custo}")
    print(f"NOS Processados: {mecanismo_prof_lim.nos_processados}")
    print(f"NOS em Memoria: {mecanismo_prof_lim.nos_em_memoria}")
    print(f"Passos: ")
    for passo in solucaoProfLim:
        print(f"Estado: {passo.estado.valor}")
        print(f"Operador: {passo.operador.incremento}")
print("")


'''
Dimensao = 3 
Custo = 243
'''
print("Solução por Profundidade Limitada Iterativa:")
if solucaoProfLimIter:
    print(f"Dimensao: {solucaoProfLimIter.dimensao}")
    print(f"Custo: {solucaoProfLimIter.custo}")
    print(f"NOS Processados: {mecanismo_prof_lim_iter.nos_processados}")
    print(f"NOS em Memoria: {mecanismo_prof_lim_iter.nos_em_memoria}")
    print(f"Passos: ")
    for passo in solucaoProfLimIter:
        print(f"Estado: {passo.estado.valor}")
        print(f"Operador: {passo.operador.incremento}")
print("")


'''
Solucao por Procura Custo Uniforme:
solução ótima - procura custo uniforme f(n) = g(n)
O custo é a prioridade, o que significa que o nó com menor custo é expandido primeiro.

Dimensao = 20
Custo = 20
'''
print("Solução por Procura Custo Uniforme:")
if solucaoProcCustoUnif:
    print(f"Dimensao: {solucaoProcCustoUnif.dimensao}")
    print(f"Custo: {solucaoProcCustoUnif.custo}")
    print(f"NOS Processados: {mecanismo_proc_custo_unif.nos_processados}")
    print(f"NOS em Memoria: {mecanismo_proc_custo_unif.nos_em_memoria}")
    print(f"Numero de estados repetidos: {mecanismo_proc_custo_unif.estados_repetidos}")
    print(f"Passos: ")
    for passo in solucaoProcCustoUnif:
        print(f"Estado: {passo.estado.valor}")
        print(f"Operador: {passo.operador.incremento}")
print("")


'''
Solucao por Procura A*:
solução ótima - – f(n) = g(n) + h(n)
esta solução é a mesma que a solução por procura custo uniforme pois ambas sao otimas
esta soluçao realiza um equilibrio entre o custo e a heuristica, ou seja,
produz o melhor resultado possivel com o menor custo possivel.

Dimensao = 20 
Custo = 20
'''
print("Solução por Procura A*:")
if solucaoProcAA:
    print(f"Dimensao: {solucaoProcAA.dimensao}")
    print(f"Custo: {solucaoProcAA.custo}")
    print(f"NOS Processados: {mecanismo_proc_AA.nos_processados}")
    print(f"NOS em Memoria: {mecanismo_proc_AA.nos_em_memoria}")
    print(f"Numero de estados repetidos: {mecanismo_proc_AA.estados_repetidos}")
    print(f"Passos: ")
    for passo in solucaoProcAA:
        print(f"Estado: {passo.estado.valor}")
        print(f"Operador: {passo.operador.incremento}")
print("")


'''
Solucao por Procura Sofrega:
solução sub-ótima - f(n) = h(n)
procura apenas pela heuristica, ou seja, procura o nó com menor custo heuristico
a procura sofrega não garante a solução otima, pois a heuristica pode ser enganadora.

Dimensao = 4 
Custo = 164
'''
print("Solução por Procura Sofrega:")
if solucaoProcSof:
    print(f"Dimensao: {solucaoProcSof.dimensao}")
    print(f"Custo: {solucaoProcSof.custo}")
    print(f"NOS Processados: {mecanismo_proc_Sof.nos_processados}")
    print(f"NOS em Memoria: {mecanismo_proc_Sof.nos_em_memoria}")
    print(f"Numero de estados repetidos: {mecanismo_proc_Sof.estados_repetidos}")
    print(f"Passos: ")
    for passo in solucaoProcSof:
        print(f"Estado: {passo.estado.valor}")
        print(f"Operador: {passo.operador.incremento}")
print("")
