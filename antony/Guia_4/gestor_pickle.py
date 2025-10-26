"""
Módulo para manejo de archivos Pickle - Ejercicio 3
Serialización y deserialización de objetos
"""
import pickle
import os
from datetime import datetime

class GestorPickle:
    def __init__(self, archivo_pickle="datos_estudiantes.pkl"):
        self.archivo_pickle = archivo_pickle
        self.datos_completos = {
            'fecha_creacion': datetime.now(),
            'ultima_actualizacion': None,
            'estudiantes': [],
            'estadisticas': {}
        }
    
    def guardar_datos_pickle(self, estudiantes):
        """Guarda los datos de estudiantes usando Pickle"""
        try:
            self.datos_completos['estudiantes'] = estudiantes
            self.datos_completos['ultima_actualizacion'] = datetime.now()
            
            # Calcular estadísticas
            if estudiantes:
                promedios = [est['promedio'] for est in estudiantes]
                self.datos_completos['estadisticas'] = {
                    'total_estudiantes': len(estudiantes),
                    'promedio_general': round(sum(promedios) / len(promedios), 2),
                    'mejor_promedio': max(promedios),
                    'peor_promedio': min(promedios)
                }
            
            with open(self.archivo_pickle, 'wb') as archivo:
                pickle.dump(self.datos_completos, archivo)
            
            print(f"Datos guardados en {self.archivo_pickle} usando Pickle")
            return True
        except Exception as e:
            print(f"Error al guardar con Pickle: {e}")
            return False
    
    def cargar_datos_pickle(self):
        """Carga los datos desde archivo Pickle"""
        try:
            if not os.path.exists(self.archivo_pickle):
                print("No existe archivo Pickle para cargar.")
                return None
            
            with open(self.archivo_pickle, 'rb') as archivo:
                datos_cargados = pickle.load(archivo)
            
            print(f"Datos cargados desde {self.archivo_pickle}")
            return datos_cargados
        except Exception as e:
            print(f"Error al cargar con Pickle: {e}")
            return None
    
    def mostrar_datos_pickle(self):
        """Muestra los datos cargados desde Pickle"""
        datos = self.cargar_datos_pickle()
        if not datos:
            return
        
        print("\n" + "=" * 70)
        print("DATOS CARGADOS DESDE ARCHIVO PICKLE")
        print("=" * 70)
        print(f"Fecha creación: {datos['fecha_creacion']}")
        print(f"Última actualización: {datos['ultima_actualizacion']}")
        
        if datos['estadisticas']:
            print("\nESTADÍSTICAS:")
            for clave, valor in datos['estadisticas'].items():
                print(f"  {clave.replace('_', ' ').title()}: {valor}")
        
        print(f"\nESTUDIANTES ({len(datos['estudiantes'])}):")
        for i, estudiante in enumerate(datos['estudiantes'], 1):
            print(f"{i}. {estudiante['nombre']} - Promedio: {estudiante['promedio']}")