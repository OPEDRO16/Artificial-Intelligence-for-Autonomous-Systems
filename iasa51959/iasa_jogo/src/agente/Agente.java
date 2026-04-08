package agente;

import ambiente.Ambiente;
import ambiente.Evento;

public class Agente {

    /**
     * Argumentos da classe agente
     */
    private Ambiente ambiente;
    private Controlo controlo;

    /**
     * Construtor da classe agente que recebe como agrumentos ambiente e controlo e os instancia
     * @param ambiente
     * @param controlo
     */
    public Agente(Ambiente ambiente,Controlo controlo) {
        this.ambiente = ambiente;
        this.controlo = controlo;
    }

    /**
     * método executar do agente, perceciona o ambiente usando o atributo ambiente do agente,
     * de acordo com esta percecao, obtem a sua açao usando o controlo
     * atua a acao
     * Uso de um modelo de dinamica com transferencia de informaçao entre o Agente e o Controlo
     */
    public void executar(){ //modelo de dinamica, transferencia de informaçao entre atividades
        Percepcao percepcao = this.percepcionar(); //processo realizado pelo agente que recebe uma preceçao usada posteriormente pelo controlo
        Accao accao = controlo.processar(percepcao); //processar realizado pelo controlo que recebe uma açao que sera entregue ao agente denovo
        this.actuar(accao); //após receber a açao do controlo ja pode atuar
    }

    /**
     * metodo de percepcionar usando o ambiente
     * @return
     */
    protected Percepcao percepcionar(){
        Evento evento = ambiente.observar();
        return new Percepcao(evento);
    }

    /**
     * metodo actuar do agente, caso a açao exista executa-a
     * @param accao
     */
    protected void actuar(Accao accao){
        if (accao != null){
            ambiente.executar(accao.getComando());
        }
    }

}
