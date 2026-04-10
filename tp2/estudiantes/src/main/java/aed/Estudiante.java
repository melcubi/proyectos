package aed;

public class Estudiante implements Comparable<Estudiante>{
    private int _id;
    private double _nota;
    private boolean _seCopio;
    private boolean _entrego;
    private int[] _examen;

    public Estudiante(int id,int cantPreguntas){
        _id = id;
        _nota = 0;
        _seCopio = false;
        _entrego = false;
        _examen = new int[cantPreguntas];

        for(int i=0;i<_examen.length;i++){
            _examen[i] = -1;
        }
    }

    @Override
    public int compareTo(Estudiante otro){
        /*
        compareTo: Quedan arriba los que no entregaron por sobre los que si entregaron.
        Si ambos entregaron o no entregaron desempatan por peor nota. 
        Si ambos empatan en nota desempatan por id mayor
        */
        
        int n = 0;
        if (this._nota - otro._nota > 0){
            n = 1;
        } else if (this._nota - otro._nota < 0){
            n = -1;
        } else {
            n = 0;
        }
        int comparador = n;

        if (this._entrego == otro._entrego){
            // si AMBOS entregaron o no entregaron

            if(comparador == 0){    //si las notas son iguales
                if(this._id < otro._id){
                    comparador = -1;
                }else{
                    comparador = 1;
                } //desempato por id
            }
        } else {
            // entrego > no entrego , el que entregó se va abajo en el heap sin importar su id o nota
            
            if (this._entrego == true){
                comparador = 1;
            } else {                  
                comparador = -1;
            }
        }
        return comparador;
    }

    public void agregarRespuesta(int p,int r){
        _examen[p] = r;
    }

    public void actualizarNota(int valor){
        _nota += valor; //asumo que valor sera +-el puntaje del ejercicio
    }

    public void entregar(){
        _entrego = true;
    }

    public void seCopio(){
        _seCopio = true;
    }

    public double obtenerNota(){
        return (_nota/_examen.length)*100;
    }

    public int[] obtenerExamen(){
        return _examen;
    }

    public int obtenerId(){
        return _id;
    }

    public boolean copio(){
        return _seCopio;
    }

    public boolean entrego(){
        return _entrego;
    }
}
