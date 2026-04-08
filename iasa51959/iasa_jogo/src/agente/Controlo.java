package agente;

public interface Controlo {
    /**
     * Método de processamento que os agentes terão para poderem decidir como agir
     * @param percepcao
     * @return
     */
    public Accao processar(Percepcao percepcao);
}
