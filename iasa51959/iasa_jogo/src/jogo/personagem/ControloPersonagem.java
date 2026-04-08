package jogo.personagem;

import agente.Accao;
import agente.Controlo;
import agente.Percepcao;
import ambiente.Evento;
import jogo.ambiente.ComandoJogo;
import jogo.ambiente.EventoJogo;
import maqest.Estado;
import maqest.MaquinaEstados;

public class ControloPersonagem implements Controlo {

    private MaquinaEstados maquest;

    /**
     * construtor do controlo do Personagem, neste são definidos os estados e as açoes,
     * para alem disso, sao criadas tambem as transiçoes que passam de um estado para outro de acordo com um evento podendo realizar uma açao ou nao
     */
    public ControloPersonagem() {
        //Conjunto de estados possiveis (Q)
        Estado procura = new Estado("Procura");
        Estado inspecao = new Estado("Inspecao");
        Estado observacao = new Estado("Observacao");
        Estado registo = new Estado("Registo");
        Accao procurar  = new Accao(ComandoJogo.PROCURAR);
        Accao aproximar = new Accao(ComandoJogo.APROXIMAR);
        Accao observar = new Accao(ComandoJogo.OBSERVAR);
        Accao fotografar = new Accao(ComandoJogo.FOTOGRAFAR);

        //uso da tal facilidade de implementaçao consecutiva
        //representam os resultados possiveis da função de saida tendo em conta as variáveis indicadas
        procura
                //por exemplo:
                //ao termos uma entrada (s,eventos) Animal que indica que um animal foi avistado, e sabendo que
                //o nosso estado atual (q) é "procura" dado pela memória de estado, temos como resultado da função de saida
                //uma ação "aproximar" (z) e é atualizado o estado atual para "observaçao" pela função de transição de estado (delta)
                .transicao(EventoJogo.ANIMAL,observacao,aproximar)
                .transicao(EventoJogo.RUIDO,inspecao,aproximar)
                .transicao(EventoJogo.SILENCIO,procura,procurar);
        //estadoAtual(q).transicao(evento(sigma),Novoestado(q'),acção(z));
        inspecao
                .transicao(EventoJogo.ANIMAL,observacao,aproximar)
                .transicao(EventoJogo.RUIDO,inspecao,procurar)
                .transicao(EventoJogo.SILENCIO,procura);
        observacao
                .transicao(EventoJogo.ANIMAL,registo,observar)
                .transicao(EventoJogo.FUGA,inspecao);
        registo
                .transicao(EventoJogo.ANIMAL,registo,fotografar)
                .transicao(EventoJogo.FOTOGRAFIA,procura)
                .transicao(EventoJogo.FUGA,procura);

        maquest = new MaquinaEstados(procura);
    }

    /**
     * método de processamento do controlo, assim como diz no diagrama de sequencia, faz uso da perceçao para obter o evento,
     * processa o mesmo atraves da maquina de estados, mostra o estado da personagem e por fim retorna a açao
     * @param percepcao
     * @return
     */
    @Override
    public Accao processar(Percepcao percepcao) {
        Evento evento = percepcao.getEvento();
        Accao accao = maquest.processar(evento);
        mostrar();
        return accao;
    }

    /**
     * método de mostrar o estado da personagem
     */
    private void mostrar(){
        System.out.println("Estado da personagem: " + getEstado().getNome()); //uso do getter da string nome do estado (nome é readonly)
    }

    /**
     * getter do estado, readonly
     * @return
     */
    public Estado getEstado() {
        return maquest.getEstado();
    }
}
