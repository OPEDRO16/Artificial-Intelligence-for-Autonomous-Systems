package maqest;

import agente.Accao;

public class Transicao {
    /**
     * Atributos read only da classe
     */
    private Accao accao;
    private Estado estadoSucessor;

    public Transicao (Estado estadoSucessor, Accao accao){
        this.accao = accao;
        this.estadoSucessor = estadoSucessor;
    }

    /**
     * Método getter do atributo accao readonly
     * @return
     */
    public Accao getAccao() {
        return accao;
    }

    /**
     * Método getter do atributo accao readonly
     * @return
     */
    public Estado getEstadoSucessor() {
        return estadoSucessor;
    }
}
