package jogo.personagem;

import agente.Accao;
import agente.Agente;
import agente.Controlo;
import agente.Percepcao;
import ambiente.Ambiente;

public class Personagem extends Agente{

    /**
     * construtor de personagem que mesmo sendo um agente não necessita de receber controlo no seu contrutor
     * @param ambiente
     */
    public Personagem(Ambiente ambiente) {
        super(ambiente,new ControloPersonagem());
    }
}
