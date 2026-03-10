import math
import os


class sistemaoptico:

    def __init__(self):
        self.indicerefraccion1 = 0.0
        self.indicerefraccion2 = 0.0
        self.angulocritico = 0.0
        self.anguloinicial = 0.0
        self.angulofinal = 0.0
        self.incrementgrados = 0.0
        self.existeangulocritico = False
        self.contador = 0

    def leer_datos(self):

        try:
            self.indicerefraccion1 = float(input("Ingrese el valor del indice de refracción del medio donde viaja el rayo antes de llegar a la superficie: ").replace(",", "."))
            if self.indicerefraccion1 < 1:
                print("No existen materiales normales con índice menor que 1, debe ser mayor o igual a 1.")
                return self.leer_datos()
        except:
            print("Valor inválido, vuelva a ingresar")
            return self.leer_datos()

        try:
            self.indicerefraccion2 = float(input("Ingrese el valor del indice de refracción del medio al que intenta pasar el rayo despues de llegar a la superficie: ").replace(",", "."))
            if self.indicerefraccion2 < 1:
                print("No existen materiales normales con índice menor que 1, debe ser mayor o igual a 1.")
                return self.leer_datos()
        except:
            print("Valor inválido, vuelva a ingresar")
            return self.leer_datos()

        try:
            self.anguloinicial = float(input("Ingrese el valor del ángulo inicial (entre 0 y menor que 90): ").replace(",", "."))
            if self.anguloinicial < 0 or self.anguloinicial >= 90:
                print("El ángulo debe estar entre 0 y menor que 90.")
                return self.leer_datos()
        except:
            print("Valor inválido, vuelva a ingresar")
            return self.leer_datos()

        try:
            self.angulofinal = float(input("Ingrese el valor del ángulo final (entre 0 y menor que 90): ").replace(",", "."))
            if self.angulofinal < 0 or self.angulofinal >= 90:
                print("El ángulo debe estar entre 0 y menor que 90.")
                return self.leer_datos()
        except:
            print("Valor inválido, vuelva a ingresar")
            return self.leer_datos()

        if self.anguloinicial > self.angulofinal:
            print("El ángulo inicial debe ser menor o igual al ángulo final.")
            return self.leer_datos()

        try:
            self.incrementgrados = float(input("Ingrese el valor del incremento (mayor que 0): ").replace(",", "."))
            if self.incrementgrados <= 0:
                print("El incremento debe ser mayor que 0.")
                return self.leer_datos()
        except:
            print("Valor inválido, vuelva a ingresar")
            return self.leer_datos()

    def calcular(self):

        if self.indicerefraccion1 > self.indicerefraccion2:
            relacionindices = self.indicerefraccion2 / self.indicerefraccion1

            if -1 <= relacionindices <= 1:
                self.angulocritico = round(math.degrees(math.asin(relacionindices)), 2)
                self.existeangulocritico = True
        else:
            self.existeangulocritico = False

        angulo = self.anguloinicial
        self.contador = 0

        print("\n--- SIMULACIÓN ---")

        while angulo <= self.angulofinal:

            print("\nÁngulo de incidencia:", angulo)

            if self.existeangulocritico and angulo >= self.angulocritico:
                print("Reflexión interna total")
                self.contador += 1
            else:
                anguloradianes = math.radians(angulo)
                operacion = (self.indicerefraccion1 * math.sin(anguloradianes)) / self.indicerefraccion2

                if -1 <= operacion <= 1:
                    angulorefraccion = math.degrees(math.asin(operacion))
                    print("Refracción")
                    print("Ángulo refractado:", angulorefraccion)
                else:
                    print("Reflexión interna total")
                    self.contador += 1

            angulo += self.incrementgrados

    def imprimir_resultados(self):

        print("\n--- RESUMEN ---")

        if self.existeangulocritico:
            print("Existe ángulo crítico")
            print("Ángulo crítico:", self.angulocritico)
        else:
            print("No existe ángulo crítico")

        print("Cantidad de reflexiones internas totales:", self.contador)

    def limpiar_pantalla(self):
        os.system("cls" if os.name == "nt" else "clear")


def main():

    sistema = sistemaoptico()
    sistema.limpiar_pantalla()

    print("SIMULACION DE ANGULO CRITICO Y REFLEXION INTERNA TOTAL")
    print("-------------------------------------------------------")

    sistema.leer_datos()
    sistema.calcular()
    sistema.imprimir_resultados()

    respuesta = input("\n¿Desea realizar otra simulación? (s/n): ")

    if respuesta.lower() == "s":
        main()
    else:
        print("Programa finalizado.")

