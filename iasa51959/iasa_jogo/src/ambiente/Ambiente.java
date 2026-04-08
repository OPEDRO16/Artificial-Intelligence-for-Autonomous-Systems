package ambiente;

public interface Ambiente{

    /**
     * métodos obrigatório para classe que implemente ambiente
     */
    void evoluir();

    /**
     * método de observação obrigatório do Ambiente
     * @return
     */
    Evento observar();

    /**
     * Método obrigatório de execuçao do ambiente
     * @param comando
     */
    void executar(Comando comando);
}
