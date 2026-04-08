package jogo.ambiente;
import ambiente.Evento;

public enum EventoJogo implements Evento {
    //Alfabeto de entrada (sigma), basicamente são simbolos de entrada (s) que podem ou não influenciar os simbolos de saida(z) atravé da função de saida (lambda)
    SILENCIO,RUIDO,ANIMAL,FUGA,FOTOGRAFIA,TERMINAR;

    /**
     * método que mosta o comando na consola, sendo um enum imprime o comando em string
     */
    public void mostrar(){
        System.out.printf("\n Evento: %s\n",this);
    }
}
