"""
Módulo para gestión básica de asistencia - Ejercicio 1
"""
import os

class GestorAsistenciaBase:
    def __init__(self, archivo_txt="asistencia.txt"):
        self.archivo_txt = archivo_txt
    
    def crear_archivo_si_no_existe(self):
        """Crea el archivo si no existe"""
        try:
            if not os.path.exists(self.archivo_txt):
                with open(self.archivo_txt, 'w', encoding='utf-8') as archivo:
                    archivo.write("REGISTRO DE ASISTENCIA\n")
                    archivo.write("=" * 30 + "\n")
                print(f"Archivo {self.archivo_txt} creado exitosamente.")
            else:
                print(f"El archivo {self.archivo_txt} ya existe.")
        except Exception as e:
            print(f"Error al crear el archivo: {e}")
    
    def registrar_asistente(self, nombre):
        """Registra un asistente en el archivo"""
        try:
            with open(self.archivo_txt, 'a', encoding='utf-8') as archivo:
                archivo.write(f"{nombre}\n")
            print(f"Asistente '{nombre}' registrado exitosamente.")
        except Exception as e:
            print(f"Error al registrar asistente: {e}")
    
    def mostrar_lista_asistencia(self):
        """Muestra la lista completa de asistentes"""
        try:
            if not os.path.exists(self.archivo_txt):
                print("El archivo de asistencia no existe.")
                return
            
            with open(self.archivo_txt, 'r', encoding='utf-8') as archivo:
                contenido = archivo.read()
            
            if contenido.strip():
                print("\n" + "=" * 40)
                print("LISTA COMPLETA DE ASISTENTES")
                print("=" * 40)
                print(contenido)
            else:
                print("No hay asistentes registrados.")
                
        except FileNotFoundError:
            print("Error: Archivo no encontrado.")
        except PermissionError:
            print("Error: No tiene permisos para leer el archivo.")
        except Exception as e:
            print(f"Error inesperado al leer el archivo: {e}")