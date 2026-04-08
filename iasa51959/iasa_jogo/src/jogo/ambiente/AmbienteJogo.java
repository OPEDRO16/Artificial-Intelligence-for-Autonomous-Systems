package jogo.ambiente;
import ambiente.Ambiente;
import ambiente.Comando;
import ambiente.Evento;

import java.util.HashMap;
import java.util.Map;
import java.util.Scanner;

public class AmbienteJogo implements Ambiente {

    /**
     * declaração do evento de jogo atual
     * do mapa que conecta a tecla que o user clicar com os eventos
     * e instanciar do scanner para ler a tecla
     */
    private EventoJogo evento;
    private Map<String, EventoJogo> eventos;
    private Scanner scanner = new Scanner(System.in);

    /**
     * instanciamos o mapa antes falado no contrutor do ambiente de jogo indicando a que evento cada tecla se refere
     */
    public AmbienteJogo(){
        eventos = new HashMap<String, EventoJogo>();
        eventos.put("s",EventoJogo.SILENCIO); //atribuição da letra clicada ao respetivo evento
        eventos.put("r",EventoJogo.RUIDO);
        eventos.put("a",EventoJogo.ANIMAL);
        eventos.put("f",EventoJogo.FUGA);
        eventos.put("o",EventoJogo.FOTOGRAFIA); //letra o, pois f já foi usado
        eventos.put("t",EventoJogo.TERMINAR);
    }

    /**
     * metodo de evolucao do jogo onde um novo evento é gerado
     */
    public void evoluir(){
        evento = gerarEvento();
    }

    /**
     * metodo de observar, onde se o evento for null não é mostrado mas é retornado indicando que não existe evento
     * @return
     */
    public Evento observar(){
        if (evento != null){ //se o evento for null o mesmo não será mostrado, no entando será devolvido
            evento.mostrar();
        }
        return evento;
    }

    /**
     * método de execuçao do comando que mostra o comando
     * @param comando
     */
    @Override
    public void executar(Comando comando) {
        comando.mostrar();
    }

    /**
     * método que gera um evento de acordo com a tecla que o user clicar
     * @return
     */
    private EventoJogo gerarEvento(){
        System.out.println("\n Evento?");
        String codigoEvento = scanner.next();
        return eventos.get(codigoEvento); //retorna o evento de acordo com o mapa usando a letra dada pelo utilizador (entrada da maquina de estado)
    }

    /**
     * getter do evento atual do jogo
     * precisamos de um método get porque a variável evento é tida como read only logo não pode ser alterada apenas lida
     * @return
     */
    public EventoJogo getEvento() {
        return evento;
    }
}
