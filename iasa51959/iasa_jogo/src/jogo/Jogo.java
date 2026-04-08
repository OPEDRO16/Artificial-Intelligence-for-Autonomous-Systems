package jogo;

import jogo.ambiente.AmbienteJogo;
import jogo.ambiente.EventoJogo;
import jogo.personagem.Personagem;

public class Jogo {

    /**
     * Declaração do Ambiente e personagem
     */
    private static AmbienteJogo ambiente;
    private static Personagem personagem;

    /**
     * método main do jogo
     * @param args
     */
    public static void main(String[] args) {
        ambiente = new AmbienteJogo();
        personagem = new Personagem(ambiente); //personagem instanciado depois do ambiente pois este necessita do mesmo
        executar();
    }

    /**
     * método de executar, em loop não explicitado pelo UML
     */
    private static void executar(){  //precisa de existir uma execução antes da verificação então usamos do while em vez do while
        //operador de loop do diagrama de sequencia
        do {
            ambiente.evoluir();
            personagem.executar();
        } while (ambiente.getEvento() != EventoJogo.TERMINAR);
    }
}
