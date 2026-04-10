package aed;

import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.BeforeEach;
import java.util.Arrays;

class testPropios {
    Edr edr;
    int d_aula;
    int cant_alumnos;
    int[] solucion;

    @BeforeEach
    void setUp(){
        d_aula = 8;
        cant_alumnos = 6;
        solucion = new int[]{9,8,7,6,5,4,3,2,1,0};

        edr = new Edr(d_aula, cant_alumnos, solucion);
    }


    void nuevo_edr() {
        double[] notas = edr.notas();
        double[] notas_esperadas = new double[]{0.0, 0.0, 0.0, 0.0, 0.0, 0.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));
    }

    @Test
    void algunos_resuelven_otros_se_copian() {
        double[] notas;
        double[] notas_esperadas;

        //algunos estudiantes resuelven un problema
        edr.resolver(0, 0, 9);
        notas = edr.notas();
        notas_esperadas = new double[]{10.0, 0.0, 0.0, 0.0, 0.0, 0.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        edr.resolver(1, 2, 7);
        notas = edr.notas();
        notas_esperadas = new double[]{10.0, 10.0, 0.0, 0.0, 0.0, 0.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        edr.resolver(2, 3, 6);
        notas = edr.notas();
        notas_esperadas = new double[]{10.0, 10.0, 10.0, 0.0, 0.0, 0.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        edr.resolver(4, 4, 5);
        notas = edr.notas();
        notas_esperadas = new double[]{10.0, 10.0, 10.0, 0.0, 10.0, 0.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        edr.resolver(1, 8, 1);
        notas = edr.notas();
        notas_esperadas = new double[]{10.0, 20.0, 10.0, 0.0, 10.0, 0.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        //aca el estudiante 5 deberia copiarse de su vecino de enfrente, que seria el est 1.
        edr.copiarse(5);
        notas = edr.notas();
        notas_esperadas = new double[]{10.0, 20.0, 10.0, 0.0, 10.0, 10.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        edr.copiarse(5);
        notas = edr.notas();
        notas_esperadas = new double[]{10.0, 20.0, 10.0, 0.0, 10.0, 20.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        //aca el estudiante 4 deberia copiarse de su vecino derecho, que seria el est 5.
        edr.copiarse(4);
        notas = edr.notas();
        notas_esperadas = new double[]{10.0, 20.0, 10.0, 0.0, 20.0, 20.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        //aca el estudiante 3 deberia copiarse de su vecino izquierdo, que seria el est 2.
        edr.copiarse(3);
        notas = edr.notas();
        notas_esperadas = new double[]{10.0, 20.0, 10.0, 10.0, 20.0, 20.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));
    }
     
    @Test 
    void dos_alumnos_se_copian_de_la_dark_web(){
        double[] notas;
        double[] notas_esperadas;

        edr.resolver(0, 0, 9);
        edr.resolver(1, 2, 7);
        edr.resolver(4, 4, 5);
        edr.resolver(1, 8, 1);
        edr.copiarse(5);
        edr.copiarse(5);


        edr.consultarDarkWeb(2, solucion);
        notas = edr.notas();
        notas_esperadas = new double[]{10.0, 20.0, 100.0, 100.0, 10.0, 20.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        edr.consultarDarkWeb(2, solucion);
        notas = edr.notas();
        notas_esperadas = new double[]{100.0, 20.0, 100.0, 100.0, 100.0, 20.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        edr.copiarse(5);
        notas = edr.notas();
        notas_esperadas = new double[]{100.0, 20.0, 100.0, 100.0, 100.0, 30.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        edr.resolver(1,2,1);
        edr.resolver(1,8,1);

        int[] copiones = edr.chequearCopias();
        int[] copiones_esperados = new int[]{0,2,3,4,5};

        assertTrue(Arrays.equals(copiones, copiones_esperados));

        NotaFinal[] notas_finales = edr.corregir();
        System.out.println("alumno" + notas_finales[0]._id + "promedio" + notas_finales[0]._nota);
        NotaFinal[] notas_finales_esperadas = new NotaFinal[]{new NotaFinal(10.0, 1)};

        assertTrue(Arrays.equals(notas_finales_esperadas, notas_finales));
        

    }
    @Test
    void un_solo_estudiante_enAula_no_copia(){
        Edr nuevo = new Edr(d_aula, 1, solucion);

        double[] notas;
        double[] notas_esperadas;

        nuevo.resolver(0, 0, 9);
        nuevo.resolver(0, 1, 8);
        nuevo.resolver(0, 2, 4);
        nuevo.resolver(0, 3, 6);
        nuevo.resolver(0, 4, 2);

        nuevo.entregar(0);
        notas = nuevo.notas();
        notas_esperadas = new double[]{30.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        int[] vecinos = nuevo.obtener_vecinos(0);
        int[] vecinos_esperados = null;
        assertTrue(Arrays.equals(vecinos_esperados, vecinos));

        int[] copiones = nuevo.chequearCopias();
        int[] copiones_esperados = new int[]{};
        assertTrue(Arrays.equals(copiones, copiones_esperados));

    }

    @Test
    void ningun_alumno_resuelve_examen_y_nadie_copio(){
        double[] notas;
        double[] notas_esperadas;

        for( int alumno = 0; alumno<cant_alumnos; alumno++){
            edr.entregar(alumno);
        }
        notas = edr.notas();
        notas_esperadas = new double[]{0.0, 0.0, 0.0, 0.0, 0.0, 0.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        int[] copiones = edr.chequearCopias();
        int[] copiones_esperados = new int[]{};
        assertTrue(Arrays.equals(copiones, copiones_esperados));
    }

    @Test
    void un_alumno_resuelve_y_dos_de_alLado_copian(){
        Edr nuevo = new Edr(d_aula, 3, solucion);

        double[] notas;
        double[] notas_esperadas;

        nuevo.resolver(1,0,9);
        nuevo.resolver(1,1,8);
        nuevo.resolver(1,2,7);
        nuevo.resolver(1,3,4);
        nuevo.resolver(1,4,4);
        nuevo.resolver(1,5,4);

        nuevo.copiarse(0);
        nuevo.copiarse(0);
        nuevo.copiarse(0);
        nuevo.copiarse(0);
        nuevo.copiarse(0);
        nuevo.copiarse(0);

        notas = nuevo.notas();
        notas_esperadas = new double[]{40.0, 40.0, 0.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        nuevo.copiarse(2);
        nuevo.copiarse(2);
        nuevo.copiarse(2);
        nuevo.copiarse(2);

        notas = nuevo.notas();
        notas_esperadas = new double[]{40.0, 40.0, 30.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        for( int alumno = 0; alumno<3; alumno++){
            nuevo.entregar(alumno);
        }

        int[] copiones = nuevo.chequearCopias();
        int[] copiones_esperados = new int[]{0,1,2};
        assertTrue(Arrays.equals(copiones, copiones_esperados));

    }

    @Test
    void estudiantes_de_los_bordes_se_copian(){
        Edr nuevo = new Edr(3, 5, solucion);

        double[] notas;
        double[] notas_esperadas; 

        nuevo.resolver(2,0,1); //responde 1ra mal
        nuevo.resolver(2,1,8);
        nuevo.resolver(2,2,7);
        nuevo.resolver(2,3,6);

        notas = nuevo.notas();
        notas_esperadas = new double[]{0.0, 0.0, 30.0, 0.0, 0.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        //estudiante 4 se copia de su vecino de adelante, estudiante 2
        nuevo.copiarse(4);
        notas = nuevo.notas();
        notas_esperadas = new double[]{0.0, 0.0, 30.0, 0.0, 0.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        //estudiante 4 se copia de su vecino de adelante, estudiante 2
        nuevo.copiarse(4);
        notas = nuevo.notas();
        notas_esperadas = new double[]{0.0, 0.0, 30.0, 0.0, 10.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        nuevo.resolver(0,0,9);
        nuevo.resolver(0,1,8);

        notas = nuevo.notas();
        notas_esperadas = new double[]{20.0, 0.0, 30.0, 0.0, 10.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        //estudiante 1 se copia de su vecino izquierdo, estudiante 0
        nuevo.copiarse(1);

        notas = nuevo.notas();
        notas_esperadas = new double[]{20.0, 10.0, 30.0, 0.0, 10.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

        //estudiante 3 se copia de su vecino izquierdo, estudiante 2
        nuevo.copiarse(3);
        nuevo.copiarse(3);

        notas = nuevo.notas();
        notas_esperadas = new double[]{20.0, 10.0, 30.0, 10.0, 10.0};
        assertTrue(Arrays.equals(notas_esperadas, notas));

    }

}