package maqest;

import agente.Accao;
import ambiente.Evento;

public class MaquinaEstados {
    /**
     * atributo readonly, estado atual da máquina tido como "q", na memória de estado
     */
    private Estado estado;

    /**
     * construtor da máquina de estados que recebe estado inicial como parametro
     * @param estadoInicial
     */
    public MaquinaEstados(Estado estadoInicial){
        this.estado = estadoInicial;
    }

    /**
     * Método processar, assim como no diagramada de sequencia, obtem uma transiçao atraves do estado que por sua vez utiliza
     * um hashmap como ligaçao entre eventos e transiçoes, passando pelo bloco alt de alternativa onde caso transiçao exista
     * é obtido estado e açao atraves da mesma, caso a transicao nao exista retorna null
     * @param evento
     * @return
     */
    public Accao processar(Evento evento){
        Accao accao = null;
        Transicao transicao = estado.processar(evento);
        if (transicao != null){
            estado = transicao.getEstadoSucessor(); //função de transição de estado (delta)
            accao = transicao.getAccao(); //função de saida (lambda)
        }
        return accao; //saida(z)
    }

    /**
     * getter do estado (readonly)
     * @return
     */
    public Estado getEstado(){
        return estado;
    }
}
