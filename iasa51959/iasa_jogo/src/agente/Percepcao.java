package agente;

import ambiente.Evento;

public class Percepcao {

    /**
     * este atributo evento e o método getEvento() garantem o read only da propriedade comando que apenas pode ser lida
     */
    private Evento evento;

    public Evento getEvento(){
        return evento;
    };

    /**
     * contrutor da classe
     * @param evento
     */
    public Percepcao(Evento evento) {
        this.evento = evento;
    }
}