package agente;

import ambiente.Comando;
import ambiente.Evento;

public class Accao {
    /**
     * este atributo comando e o método getComando() garantem o read only da propriedade comando que apenas pode ser lida
     */
    private Comando comando;
    public Comando getComando(){
        return comando;
    }

    /**
     * Construtor da classe Accao
     * @param comando
     */
    public Accao(Comando comando){
        this.comando = comando;
    }
}
