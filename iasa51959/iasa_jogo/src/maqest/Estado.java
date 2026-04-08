package maqest;

import agente.Accao;
import ambiente.Evento;

import java.util.HashMap;
import java.util.Map;

public class Estado {
    /**
     * atributos readonly, nome do evento e Mapa de ligaçao entre evento e transições
     */
    private String nome;
    private Map<Evento, Transicao> transicoes;

    /**
     * construtor do estado, definiçao do map das transiçoes como hashmap
     * @param nome
     */
    public Estado(String nome){
        this.nome = nome;
        this.transicoes = new HashMap<Evento,Transicao>();
    }

    /**
     * método processar, que retorna a trnasiçao de acordo com o evento
     * @param evento
     * @return
     */
    public Transicao processar(Evento evento){
        return transicoes.get(evento);
    }

    /**
     * método que retorna o estado que o executou, para facilitar execuçao consecutiva
     * método de transição (versão para quando não é dada uma açao)
     * @param evento
     * @param estadoSucessor
     * @return
     */
    public Estado transicao(Evento evento, Estado estadoSucessor){
        transicoes.put(evento,new Transicao(estadoSucessor,null));
        return this;
    }

    /**
     * método que retorna o estado que o executou, para facilitar execuçao consecutiva
     * método de transição (versão para quando é dada uma açao)
     * @param evento
     * @param estadoSucessor
     * @return
     */
    public Estado transicao(Evento evento, Estado estadoSucessor, Accao accao){
        transicoes.put(evento,new Transicao(estadoSucessor,accao));
        return this;
    }

    /**
     * getter do atributo readonly nome
     * @return
     */
    public String getNome(){
        return nome;
    }

}
