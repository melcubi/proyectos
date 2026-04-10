package aed;

import java.util.ArrayList;

public class Heap<T extends Comparable<T>> {
    private ArrayList<Heap<T>.HandleHeap<T>> _elementos; 
    private int _tamaño;


    public Heap(T[] elementos, int tamaño){
        _elementos = new ArrayList<Heap<T>.HandleHeap<T>>(_tamaño);

        for(int i=0;i<tamaño;i++){ //O(tamaño)
            _elementos.add(new HandleHeap<T>(i,elementos[i]));
        }
        _tamaño = tamaño;
    }

    public ArrayList<Heap<T>.HandleHeap<T>> pasarHandles(){
        //devuelve un ArrayList con los elementos del array
        ArrayList<Heap<T>.HandleHeap<T>> res = new ArrayList<Heap<T>.HandleHeap<T>>(_tamaño);

        for(int i=0;i<_tamaño;i++){ //O(tamaño)
            res.add(_elementos.get(i));
        }
        return res;
    }

    public class HandleHeap<T>{
        int indice;
        T valor;
        
        private HandleHeap(int i, T val){
            indice = i;
            valor = val;
        }

        public int index(){
            return indice;
        }

        public T valor(){
            return valor;
        }

        public void actualizar(){
            Heap.this.actualizar(indice);
        }


        public void actualizar_index(int nuevo_indice){
            indice = nuevo_indice;
        }

    }

    public int tamaño(){
        return _tamaño;
    }

    public int obtener_padre(int i){
        int padre = (i-1)/2;
        return padre;
    }

    public void swap(int i, int j){
        Heap<T>.HandleHeap<T> reemplazo = _elementos.get(i); // guarda primer elemento
        //guarda en un indice el otro elemento
        _elementos.set(i,_elementos.get(j));

        //coloca en el indice restante el reemplazo
        _elementos.set(j,reemplazo);

        //actualiza los nuevos indices de los elementos
        _elementos.get(i).actualizar_index(j);
        _elementos.get(j).actualizar_index(i);

        //O(1)
    }

    public int subir(int i){
        int actual = i;

        //si elemento no es la raiz
        if(actual!=0){
            int padre = obtener_padre(actual);
            T valor_actual = _elementos.get(actual).valor();
            int comparador = valor_actual.compareTo(_elementos.get(padre).valor()); 

            // si valor actual es mas chico que su padre, los intercambio
            if(comparador < 0){
                swap(actual,padre);

                //recursion en padre pues donde antes estaba padre ahora esta mi actual
                subir(padre); //O(log tamaño) 
            }
        }
        
        //retorna actual solamente si es raiz o si el elemento es mas grande que su padre
        return actual;
    }



    public int encolar(Heap<T>.HandleHeap<T> valor){
        /*encolar requiere que haya lugar para encolar, en nuestro caso se encolan k elems que ya fueron desencolados
        tambien requerimos que ese valor no pertenece al heap, en nuestro caso nunca va a ocurrir*/

        //agrega al final del heap ( en la pos tamaño) al elemento
        _elementos.set(_tamaño,valor);

        _tamaño += 1;

        int i = subir(_tamaño - 1); // sube al elemento de ser necesario y devuelve indice actual
        return i;

        //COSTO FINAL = costo de subir = O(log tamaño)
    }

    public T consultarMin(){

        if(_tamaño != 0){
            return _elementos.get(0).valor();

        }else{
            return null;
        }

        //O(1)
    }

    private int obtener_hijo_izq(int i){
        return 2*i + 1;
    }

    private int obtener_hijo_der(int i){
        return 2*i + 2; 
    }

    private int obtener_hijo_minimo(int der, int izq){
        T valor_der = _elementos.get(der).valor();
        T valor_izq = _elementos.get(izq).valor();

        if(valor_izq.compareTo(valor_der) <= 0){
            return izq;
        }else{
            return der;
        }

        //O(1)
    }

    public void modificar(int i, Heap<T>.HandleHeap<T> valor){
        _elementos.set(i,valor);
    }


    private int bajar(int i){
        int actual = i;
        T valor_actual = _elementos.get(actual).valor();

        int hijo_izq = obtener_hijo_izq(actual);
        int hijo_der = obtener_hijo_der(actual);

        //CASO NO TIENE HIJOS
        if(hijo_izq >= _tamaño){ // O(1)
            return actual;

        }
        //CASO SOLO TIENE UN HIJO (EL IZQUIERDO) tiene costo O(1)
        else if(hijo_izq < _tamaño && hijo_der >= _tamaño){
            T valor_izq = _elementos.get(hijo_izq).valor();

            //si el actual es MAYOR que su hijo
            if(valor_izq.compareTo(valor_actual) < 0){
                swap(actual,hijo_izq);
                return hijo_izq;
            } //el actual es MENOR que su hijo
            else{
                return actual;
            }
        }
        //CASO TIENE DOS HIJOS tiene costo O(log tamaño) pues al hacer swap con un solo hijo descarta toda la rama del otro.
        else{
            int hijo_min = obtener_hijo_minimo(hijo_der,hijo_izq);
            T valor_min = _elementos.get(hijo_min).valor();

            //si el hijo mas chico es MAYOR que el actual
            if(valor_actual.compareTo(valor_min) <= 0){
                return actual;

            } //si el ACTUAL es MAYOR a su hijo MIN 
            else{
                swap(actual,hijo_min); //los intercambia
                bajar(hijo_min); // recursion en pos hijo_min porque ahora es el indice del actual
            }
        }
        return actual;

        //COSTO PEOR CASO = O(log tamaño)
    }

    public T desencolarMin(){
        T min = consultarMin();
        _elementos.set(0,_elementos.get(_tamaño - 1)); //pone el ultimo elemento del heap como la raiz
        _tamaño -= 1; // achica el tamaño del heap

        if(_tamaño > 1){
            bajar(0); //O(log tamaño)
        }
        return min;
    }
    
    public int actualizar(int i){
        //sube o baja de ser necesario
        int res = subir(i); 
        res = bajar(i);
        return res;

        //COSTO TOTAL = O(log tamaño)
    } 
}
