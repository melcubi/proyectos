package aed;

public class NotaFinal implements Comparable<NotaFinal> {
    public double _nota;
    public int _id;

    public NotaFinal(double nota, int id){
        _nota = nota;
        _id = id;
    }

    public int compareTo(NotaFinal otra){
        if (otra._id != this._id){
            return this._id - otra._id;
        }
        return Double.compare(this._nota, otra._nota);
    }


     @Override
    public boolean equals(Object otro) {
        //dos objetos de tipo NotaFinal son iguales si sus notas y ids son iguales
        
        if(otro==null){
            return false;
        }
        if(otro.getClass() != this.getClass()){
            return false;
        }
        NotaFinal otraNota = (NotaFinal) otro;
        return this._id == otraNota._id && this._nota == otraNota._nota;
    }

}
