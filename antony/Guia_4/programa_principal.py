"""
PROGRAMA INTEGRAL UCSM - Módulo Principal
Combina todos los ejercicios en una aplicación unificada
"""
from asistencia_base import GestorAsistenciaBase
from gestor_formatos import GestorMultiFormato
from gestor_pickle import GestorPickle

class ProgramaIntegralUCSM:
    def __init__(self):
        self.gestor_asistencia = GestorAsistenciaBase()
        self.gestor_formatos = GestorMultiFormato()
        self.gestor_pickle = GestorPickle()
        self.ejecutando = True
    
    def mostrar_menu_principal(self):
        """Muestra el menú principal del programa"""
        print("\n" + "=" * 60)
        print("PROGRAMA INTEGRAL UCSM - GESTIÓN ACADÉMICA")
        print("=" * 60)
        print("1. Ejercicio 1 - Gestión de Asistencia (TXT)")
        print("2. Ejercicio 2 - Multi-Formatos (TXT, CSV, JSON, Excel)")
        print("3. Ejercicio 3 - Programa Integral con Pickle")
        print("4. Salir")
        print("=" * 60)
    
    def ejecutar_ejercicio_1(self):
        """Ejecuta las funciones del Ejercicio 1"""
        print("\n" + "=" * 40)
        print("EJERCICIO 1 - GESTIÓN DE ASISTENCIA")
        print("=" * 40)
        
        self.gestor_asistencia.crear_archivo_si_no_existe()
        
        while True:
            print("\nOpciones de Asistencia:")
            print("1. Registrar asistente")
            print("2. Mostrar lista de asistencia")
            print("3. Volver al menú principal")
            
            opcion = input("Seleccione una opción: ").strip()
            
            if opcion == "1":
                nombre = input("Ingrese el nombre del asistente: ").strip()
                if nombre:
                    self.gestor_asistencia.registrar_asistente(nombre)
                else:
                    print("El nombre no puede estar vacío.")
            elif opcion == "2":
                self.gestor_asistencia.mostrar_lista_asistencia()
            elif opcion == "3":
                break
            else:
                print("Opción no válida.")
    
    def ejecutar_ejercicio_2(self):
        """Ejecuta las funciones del Ejercicio 2"""
        print("\n" + "=" * 40)
        print("EJERCICIO 2 - MULTI-FORMATOS")
        print("=" * 40)
        
        while True:
            print("\nOpciones de Multi-Formatos:")
            print("1. Agregar estudiante con notas")
            print("2. Mostrar estudiantes registrados")
            print("3. Guardar en TODOS los formatos")
            print("4. Guardar en formato específico")
            print("5. Volver al menú principal")
            
            opcion = input("Seleccione una opción: ").strip()
            
            if opcion == "1":
                nombre = input("Nombre del estudiante: ").strip()
                if nombre:
                    try:
                        notas_str = input("Ingrese las notas separadas por coma (ej: 15,18,20): ")
                        notas = [float(nota.strip()) for nota in notas_str.split(',') if nota.strip()]
                        self.gestor_formatos.agregar_estudiante(nombre, notas)
                    except ValueError:
                        print("Error: Las notas deben ser números válidos.")
                else:
                    print("El nombre no puede estar vacío.")
            
            elif opcion == "2":
                self.gestor_formatos.mostrar_estudiantes()
            
            elif opcion == "3":
                if self.gestor_formatos.estudiantes:
                    self.gestor_formatos.guardar_todos_formatos()
                else:
                    print("No hay estudiantes para guardar.")
            
            elif opcion == "4":
                if self.gestor_formatos.estudiantes:
                    print("\nFormatos disponibles:")
                    print("1. TXT (Texto plano)")
                    print("2. CSV")
                    print("3. JSON")
                    print("4. Excel")
                    
                    formato = input("Seleccione formato: ").strip()
                    if formato == "1":
                        self.gestor_formatos.guardar_txt()
                    elif formato == "2":
                        self.gestor_formatos.guardar_csv()
                    elif formato == "3":
                        self.gestor_formatos.guardar_json()
                    elif formato == "4":
                        self.gestor_formatos.guardar_excel()
                    else:
                        print("Formato no válido.")
                else:
                    print("No hay estudiantes para guardar.")
            
            elif opcion == "5":
                break
            else:
                print("Opción no válida.")
    
    def ejecutar_ejercicio_3(self):
        """Ejecuta las funciones del Ejercicio 3 - Programa Integral"""
        print("\n" + "=" * 50)
        print("EJERCICIO 3 - PROGRAMA INTEGRAL CON PICKLE")
        print("=" * 50)
        
        while True:
            print("\nOpciones Integrales:")
            print("1. Guardar datos actuales en Pickle")
            print("2. Cargar y mostrar datos desde Pickle")
            print("3. Ejecutar flujo completo (Ej1 + Ej2 + Pickle)")
            print("4. Volver al menú principal")
            
            opcion = input("Seleccione una opción: ").strip()
            
            if opcion == "1":
                if self.gestor_formatos.estudiantes:
                    self.gestor_pickle.guardar_datos_pickle(self.gestor_formatos.estudiantes)
                else:
                    print("No hay datos de estudiantes para guardar.")
            
            elif opcion == "2":
                self.gestor_pickle.mostrar_datos_pickle()
            
            elif opcion == "3":
                print("\n--- INICIANDO FLUJO COMPLETO ---")
                
                # Ejercicio 1
                print("\n1. Registrando asistentes...")
                self.gestor_asistencia.crear_archivo_si_no_existe()
                self.gestor_asistencia.registrar_asistente("Juan Pérez")
                self.gestor_asistencia.registrar_asistente("María García")
                self.gestor_asistencia.mostrar_lista_asistencia()
                
                # Ejercicio 2
                print("\n2. Agregando estudiantes con notas...")
                self.gestor_formatos.agregar_estudiante("Ana Torres", [15, 18, 20])
                self.gestor_formatos.agregar_estudiante("Carlos López", [12, 16, 19])
                self.gestor_formatos.agregar_estudiante("Laura Mendoza", [17, 19, 20])
                self.gestor_formatos.mostrar_estudiantes()
                self.gestor_formatos.guardar_todos_formatos()
                
                # Ejercicio 3 con Pickle
                print("\n3. Guardando en Pickle...")
                self.gestor_pickle.guardar_datos_pickle(self.gestor_formatos.estudiantes)
                print("\n4. Cargando desde Pickle...")
                self.gestor_pickle.mostrar_datos_pickle()
                
                print("\n--- FLUJO COMPLETO FINALIZADO ---")
            
            elif opcion == "4":
                break
            else:
                print("Opción no válida.")
    
    def ejecutar(self):
        """Método principal que ejecuta el programa"""
        print("Bienvenido al Programa Integral UCSM")
        
        while self.ejecutando:
            self.mostrar_menu_principal()
            opcion = input("Seleccione una opción (1-4): ").strip()
            
            if opcion == "1":
                self.ejecutar_ejercicio_1()
            elif opcion == "2":
                self.ejecutar_ejercicio_2()
            elif opcion == "3":
                self.ejecutar_ejercicio_3()
            elif opcion == "4":
                print("¡Gracias por usar el Programa Integral UCSM!")
                self.ejecutando = False
            else:
                print("Opción no válida. Por favor, seleccione 1-4.")
if __name__ == "__main__":
    programa = ProgramaIntegralUCSM()
    programa.ejecutar()