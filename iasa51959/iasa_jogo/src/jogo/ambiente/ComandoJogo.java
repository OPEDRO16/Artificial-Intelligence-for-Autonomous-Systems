package jogo.ambiente;
import ambiente.Comando;

public enum ComandoJogo implements Comando {
    //Alfabeto de saida (Z), basicamente são simbolos de saida (z) que são determindaos pela função de saida (lambda) que pode depender ou não das entradas (s E sigma)
    PROCURAR,APROXIMAR,OBSERVAR,FOTOGRAFAR;

    /**
     * método que mosta o comando na consola, sendo um enum imprime o comando em string
     */
    public void mostrar(){
        System.out.printf("\n Comando: %s\n",this);
    }
}
