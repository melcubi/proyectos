package aed;
import java.util.ArrayList;

public class Edr {
    private int[] examenCanonico;
    private Heap<Estudiante> heapPorNotas; 
    private ArrayList<Heap<Estudiante>.HandleHeap<Estudiante>> handlesEstudiante;
    private int[][] cantRespuestas; 
    private int fila;
    private int copiones;

    public Edr(int LadoAula, int Cant_estudiantes, int[] ExamenCanonico) {
        fila = LadoAula;

        copiones = 0;

        //guarda sin aliasing el examen canonico. Tiene tiempo O(R)
        examenCanonico = new int[ExamenCanonico.length];
        for(int i=0;i<ExamenCanonico.length;i++){
            examenCanonico[i] = ExamenCanonico[i];
        }

        /*crea a cada uno de los estudiantes, al crear un estudiante tambien inicializa su examen 
            en un arreglo por lo que el costo es O(E*R)*/
        Estudiante[] estudiantes = new Estudiante[Cant_estudiantes];
        for(int i=0;i<Cant_estudiantes;i++){
            estudiantes[i] = new Estudiante(i, ExamenCanonico.length);
        }

        //inicializa el heap (que esta implementado en array) en costo O(R)
        heapPorNotas = new Heap<Estudiante>(estudiantes,Cant_estudiantes);

        //Guarda los handles de cada estudiante
        handlesEstudiante = heapPorNotas.pasarHandles();

        /*crea un array del largo del examenCanonico donde cada pos tendra un arreglo de 10 posiciones
            aca es donde se van a guardar la cantidad de estudiantes que contestaron cada rta a cada pregunta*/
        cantRespuestas = new int[examenCanonico.length][10];
        for(int p=0;p<cantRespuestas.length;p++){ //O(R)
            for(int r=0;r<10;r++){ // como las respuestas son acotadas (10 pos respuestas) esto cuesta O(10) = O(1)
                cantRespuestas[p][r] = 0;
            }
        }

        // COSTO TOTAL = O(R) + O(E*R) + O(R) + O(R) + O(1) = O(R*E)
    }

//-------------------------------------------------NOTAS--------------------------------------------------------------------------

    public double[] notas(){    
        double[] notas_por_id = new double[handlesEstudiante.size()]; 

        for (int i = 0; i < handlesEstudiante.size(); i++){ //O(E)
            notas_por_id[i] = handlesEstudiante.get(i).valor.obtenerNota(); //O(1)
        }
            
        return notas_por_id;

        //COSTO TOTAL = O(E)
    }


//------------------------------------------------COPIARSE------------------------------------------------------------------------


    public void agregarRespuestaAEstudiante(Heap<Estudiante>.HandleHeap<Estudiante> handle, int preg, int rta){
        /*Esta funcion recibe el handle de un estudiante, una pregunta y respuesta. Actualiza el examen del 
            estudiante y actualiza el heapPorNotas dependiendo si el estudiante respondio bien o no.
            esta funcion cuesta O(log E)*/

        Heap<Estudiante>.HandleHeap<Estudiante> estudiante = handle;

        //si el estudiante ya habia respondido a esa pregunta, actualiza el observador cantRespuestas 
        if(estudiante.valor().obtenerExamen()[preg] !=-1){
            cantRespuestas[preg][estudiante.valor().obtenerExamen()[preg]]-=1;
        }

        estudiante.valor().agregarRespuesta(preg, rta);

        //si la nueva respuesta era correcta, actualiza el heapPorNotas.
        if(rta== examenCanonico[preg]){
            estudiante.valor().actualizarNota(1); //O(log E)
            estudiante.actualizar();
        }

        cantRespuestas[preg][rta]+=1;
    }
        



    public void copiarse(int estudiante) {
        Heap<Estudiante>.HandleHeap<Estudiante> handle_est = handlesEstudiante.get(estudiante); //O(1)

        int[] examen_est = handle_est.valor().obtenerExamen();
        int[] vecinos = vecinos(estudiante); //costo O(1)

        //esta operacion cuesta O(R) porque recorre todo el examen.
        int[] rta_vecinos = respuestasPorVecino(vecinos, examen_est); //O(R)

        int j = 0;
        for(int i= 1; i<rta_vecinos.length; i++){ //O(3) = O(1) , se fija que vecino tiene mas rtas 
            if(rta_vecinos[i]> rta_vecinos[j]){
                j = i;
            }else if(rta_vecinos[i]== rta_vecinos[j]){
                //desempata por id si son iguales
                if(vecinos[i] > vecinos[j]){
                    j = i;
                }
            }
        }

        int vecino_mas_rta = vecinos[j];
        int[] examen_vecino = handlesEstudiante.get(vecino_mas_rta).valor().obtenerExamen();

        //busca la primera pregunta que tiene el vecino a copiar que no tiene el estudiante
        int primera_preg = 0;
        for(int i=0;i<examenCanonico.length;i++){ //O(R)
            if(examen_vecino[i]!=-1 && examen_vecino[i]!=examen_est[i]){
                primera_preg = i;
                break;
            }
        }

        agregarRespuestaAEstudiante(handle_est, primera_preg, examen_vecino[primera_preg]); // O(log E) pues actualiza heap
        
        //COSTO TOTAL = o(1)+O(1)+O(R) + O(1) + O(R) + O(log E) = O(R+ log E)
    }



    public int[] respuestasPorVecino(int[] vecinos, int[] examen_estudiante){
        //devuelve un array que contiene cuantas respuestas distintas al estudiante tiene cada vecino
        int[] rta_vecinos = new int[vecinos.length];

        for(int i = 0; i<examenCanonico.length; i++){ //recorre todo el examen O(R)
            for(int j = 0; j<vecinos.length; j++){ // O(3) = O(1) 
                Heap<Estudiante>.HandleHeap<Estudiante> handle_vecino = handlesEstudiante.get(vecinos[j]);
                
                //si el vecino tiene una respuesta que el estudiante no tiene, le suma uno a su contador
                if(handle_vecino.valor().obtenerExamen()[i] != -1 && examen_estudiante[i] ==-1 ){ 
                    rta_vecinos[j] += 1;
                }
            }
        }

        return rta_vecinos;

        //COSTO TOTAL = O(R)
    }

//-----------------------------------------------RESOLVER----------------------------------------------------------------

    public int[] vecinos( int estudiante){
        int[] casi_vecinos = obtener_vecinos(estudiante); //O(1)
        /*como obtener vecinos puede devolver posiciones con valores en -1 (que significan que no tienen un vecino) 
            recorre vecinos_indice para crear una variable vecinos que no contiene posiciones con -1.*/
    
        int cant_vecinos = 0 ;
        for(int i = 0; i<3; i++){ //O(3) = O(1)
            if(casi_vecinos[i] != -1 ){
                cant_vecinos += 1;
            }
        }

        int[] vecinos = new int[cant_vecinos];
        int k=0;
        for(int j = 0; j<casi_vecinos.length; j++){ //O(3) = O(1)
            if(casi_vecinos[j] != -1){
                vecinos[k] = casi_vecinos[j];
                k+=1;
            }
        }
        return vecinos;

        //COSTO TOTAL = O(1)
    }



    public int[] obtener_vecinos(int i){
        int estudiante = i;
        int max_est_por_fila = fila/2;

        /*si el largo de la fila es impar, la cant de estudiantes por fila es
            la division entera del largo de la fila por dos mas uno*/
        if(fila%2 == 1){
            max_est_por_fila += 1;
        }

        //inicializa el array de vecinos (que son max 3) en -1
        int[]res = new int[3]; 
        for(int j =0; j<3; j++){ //O(3) = O(1)
            res[j] =-1;
        }

        //si solo hay un estudiante entonces no tiene vecino.
        if(handlesEstudiante.size() ==1){
            return null;
        }

        //borde izquierdo del aula
        if(estudiante%max_est_por_fila == 0){

            if(estudiante != 0){
                res[2] = estudiante - max_est_por_fila;    
            }
            //no es el ultimo estudiante
            if(estudiante + 1 < handlesEstudiante.size()){
                res[1] =estudiante +1;
            }

        //borde derecho        
        }else if(estudiante%max_est_por_fila == max_est_por_fila-1){
                //si no es el primer estudiante del borde derecho
                if(estudiante != max_est_por_fila-1){
                    res[2] = estudiante - max_est_por_fila;
                }    

                res[0] = estudiante-1;  
                      
        }else{ 
            //si no esta en la primera fila 
            if(estudiante> max_est_por_fila){
                res[2] = estudiante - max_est_por_fila;

            }
            //si no es el ultimoe estudiante
            if(estudiante + 1 < handlesEstudiante.size()){
                res[1] =estudiante +1;
            }

            res[0] = estudiante-1;
        }

        return res;  

        //COSTO TOTAL = O(1) (porque son todas comparaciones)
    }
        

    public void resolver(int estudiante, int NroEjercicio, int res) {
        Heap<Estudiante>.HandleHeap<Estudiante> handle_est = handlesEstudiante.get(estudiante); //O(1)

        int[] examen_est = handle_est.valor().obtenerExamen();

        //si el estudiante habia contestado la pregunta, la quita del contador de respuestas y de ser necesario le baja la nota
        if(examen_est[NroEjercicio] != -1){ //O(1)
            int rta_anterior = examen_est[NroEjercicio];
            cantRespuestas[NroEjercicio][rta_anterior] -= 1;

            if(rta_anterior == examenCanonico[NroEjercicio]){
                handle_est.valor().actualizarNota(-1);;
            }

        }

        agregarRespuestaAEstudiante(handle_est, NroEjercicio, res); //O(log E ) porque actualiza el heap

        //COSTO TOTAL = O(1) + O(log E) = O(log E)
    }



//------------------------------------------------CONSULTAR DARK WEB-------------------------------------------------------

    public void consultarDarkWeb(int n, int[] examenDW) {
        Estudiante[] peores_estudiantes = new Estudiante[n]; 

        for(int i=0;i<n;i++){ //O(N)
            peores_estudiantes[i] = heapPorNotas.desencolarMin(); //O(log E) 

            for(int p=0;p<examenDW.length;p++){ //O(R) pues recorre todo el examen
                int puntaje = 0;

                //el estudiante tenia una respuesta a esa pregunta
                if(peores_estudiantes[i].obtenerExamen()[p] !=-1){
                    cantRespuestas[p][peores_estudiantes[i].obtenerExamen()[p]] -=1;
                }

                //caso 1: si la respuesta anterior del estudiante era correcta y la del examenDW no lo era 
                if(peores_estudiantes[i].obtenerExamen()[p] == examenCanonico[p] && examenDW[p] != examenCanonico[p]){
                    puntaje = -1;

                //caso 2: la respuesta del estudiante era incorrecta pero la del examenDW es correcta 
                }else if(peores_estudiantes[i].obtenerExamen()[p] != examenCanonico[p] && examenDW[p] == examenCanonico[p]){
                    puntaje = +1;
                }

                //caso 3: si el estudiante tiene la misma rta del examenDW y ambas son correctas pero eso no suma nada 
                
                cantRespuestas[p][examenDW[p]]+=1; //O(1)
                peores_estudiantes[i].agregarRespuesta(p, examenDW[p]); //O(1)
                peores_estudiantes[i].actualizarNota(puntaje); // O(log E)
                //agrega la respuesta directamente por estudiante porque en este caso deja de existir en el heap entonces no hace actualizar
            }
        }

        //vuelve a agregar al heapPorNotas a los estudiantes que desencole
        for(int i=0;i<n;i++){ //O(n)
            heapPorNotas.encolar(handlesEstudiante.get(peores_estudiantes[i].obtenerId())); //O(log E)
        }

        //COSTO TOTAL = O(N(log E + R +log E )) + O(n(log E)) = O(n(log E + R))
    }
 

//-------------------------------------------------ENTREGAR-------------------------------------------------------------

    public void entregar(int estudiante) {
        Heap<Estudiante>.HandleHeap<Estudiante> handle_est = handlesEstudiante.get(estudiante); //O(1)
        handle_est.valor().entregar(); //O(1)
        handle_est.actualizar(); //O(log E) ya que el heap prioriza a quienes no entregaron

        //COSTO TOTAL = O(log E)
    }
    

//-----------------------------------------------------CORREGIR---------------------------------------------------------

    public NotaFinal[] corregir() {         
        Estudiante[] mejor_a_peor_nota = new Estudiante[heapPorNotas.tamaño()]; 

        for (int i = heapPorNotas.tamaño()-1; i >= 0; i--){ //O(E) x O(log E) = O(E . log E)
            mejor_a_peor_nota[i] = heapPorNotas.desencolarMin(); //desencolar (baja el Estudiante en el heap) es O(log E)
        }

        Estudiante[] buenos_estudiantes = buenosEstudiantes(mejor_a_peor_nota); //O(E)

        NotaFinal[] res = new NotaFinal[buenos_estudiantes.length]; 
    
        for (int i = 0; i < handlesEstudiante.size()-copiones; i++){    //O(E) -> a lo sumo no_copiaron = cant estudaintes
            
            double nota = buenos_estudiantes[i].obtenerNota();
            int id = buenos_estudiantes[i].obtenerId();

            NotaFinal est_notaFinal = new NotaFinal(nota,id);
            res[i] = est_notaFinal;
        }

        return res;

        //COSTO TOTAL = O(E.log(E)) + 2.O(E) = O(E.log(E))
    }   



    private Estudiante[] buenosEstudiantes(Estudiante[] estudiantes){
        Estudiante[] buenos_estudiantes = new Estudiante[handlesEstudiante.size()-copiones]; 

        int no_copiaron = 0;    //contador de estudiantes que no se copiaron
        for (int i = 0; i < estudiantes.length; i++){  //O(E)

            if (estudiantes[i].copio() == false){
                //si mejor_a_peor_nota[i] no copio entonces es un "buen estudiante"
                buenos_estudiantes[no_copiaron] = estudiantes[i];
                no_copiaron = no_copiaron + 1;
            }
        }

        return buenos_estudiantes;

        //COSTO TOTAL = O(E)
    }


//-------------------------------------------------------CHEQUEAR COPIAS-------------------------------------------------

    private boolean estudianteSeCopio(Heap<Estudiante>.HandleHeap<Estudiante> estudiante,int preg,int rta){
        double res = (double) (cantRespuestas[preg][rta]-1)/(handlesEstudiante.size()-1);
        return res >= 0.25;
    }

    public int[] chequearCopias() {
        int[] copiaron = new int[handlesEstudiante.size()];//es el tamaño maximo que tendria

        copiones = 0;

        for(int i=0;i<handlesEstudiante.size();i++){ //O(E)
            int p=0;
            int preguntas_vacias = 0;
            boolean seCopio = true; //cuando una pregunta no se considere "copiada" , seCopio cambia

            while(seCopio && p<examenCanonico.length){ //maximo O(R) , es decir que se copio en todas las preg
                // caso : respondio la pregunta 
                if(handlesEstudiante.get(i).valor().obtenerExamen()[p]!=-1){
                    seCopio = estudianteSeCopio(handlesEstudiante.get(i),p,handlesEstudiante.get(i).valor().obtenerExamen()[p]); //O(1)
                }else{
                    preguntas_vacias +=1;
                }

                p+=1;
            }


            if(seCopio && preguntas_vacias<examenCanonico.length){
                copiaron[copiones] = i;
                handlesEstudiante.get(i).valor().seCopio(); //cambio el atributo del estudiante 
                copiones +=1;
            }
        }

        int[] res = new int[copiones]; //pasa todos los que se copiaron a un nuevo array redimensionado a la cantidad de copiones
        
        for(int i=0;i<copiones;i++){ //PEOR CASO todos se copiaron -> O(R)
            res[i] = copiaron[i];
        }
        return res;

        //COSTO TOTAL = O(E*R) + O(R) = O(R)
    }
}
