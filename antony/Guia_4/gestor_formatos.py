"""
Módulo para manejar múltiples formatos de archivo - Ejercicio 2
Maneja TXT, CSV, JSON y Excel
"""
import csv
import json
import pandas as pd
from datetime import datetime
import os

class GestorMultiFormato:
    def __init__(self):
        self.estudiantes = []
    
    def agregar_estudiante(self, nombre, notas):
        """Agrega un estudiante con sus notas"""
        promedio = sum(notas) / len(notas) if notas else 0
        estudiante = {
            'nombre': nombre,
            'notas': notas,
            'promedio': round(promedio, 2)
        }
        self.estudiantes.append(estudiante)
        print(f"Estudiante '{nombre}' agregado con promedio: {promedio:.2f}")
    
    def guardar_txt(self, archivo="estudiantes.txt"):
        """Guarda en formato texto plano"""
        try:
            with open(archivo, 'w', encoding='utf-8') as archivo_txt:
                archivo_txt.write("REGISTRO DE ESTUDIANTES - UCSM\n")
                archivo_txt.write("=" * 50 + "\n")
                archivo_txt.write(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                
                for i, estudiante in enumerate(self.estudiantes, 1):
                    archivo_txt.write(f"{i}. Nombre: {estudiante['nombre']}\n")
                    archivo_txt.write(f"   Notas: {estudiante['notas']}\n")
                    archivo_txt.write(f"   Promedio: {estudiante['promedio']}\n")
                    archivo_txt.write("-" * 30 + "\n")
            
            print(f"Datos guardados en {archivo}")
        except Exception as e:
            print(f"Error al guardar TXT: {e}")
    
    def guardar_csv(self, archivo="estudiantes.csv"):
        """Guarda en formato CSV"""
        try:
            with open(archivo, 'w', newline='', encoding='utf-8') as archivo_csv:
                writer = csv.writer(archivo_csv)
                writer.writerow(['Nombre', 'Notas', 'Promedio'])
                
                for estudiante in self.estudiantes:
                    writer.writerow([
                        estudiante['nombre'],
                        ';'.join(map(str, estudiante['notas'])),
                        estudiante['promedio']
                    ])
            
            print(f"Datos guardados en {archivo}")
        except Exception as e:
            print(f"Error al guardar CSV: {e}")
    
    def guardar_json(self, archivo="estudiantes.json"):
        """Guarda en formato JSON"""
        try:
            with open(archivo, 'w', encoding='utf-8') as archivo_json:
                json.dump({
                    'fecha_exportacion': datetime.now().isoformat(),
                    'total_estudiantes': len(self.estudiantes),
                    'estudiantes': self.estudiantes
                }, archivo_json, indent=2, ensure_ascii=False)
            
            print(f"Datos guardados en {archivo}")
        except Exception as e:
            print(f"Error al guardar JSON: {e}")
    
    def guardar_excel(self, archivo="estudiantes.xlsx"):
        """Guarda en formato Excel"""
        try:
            # Preparar datos para DataFrame
            datos = []
            for estudiante in self.estudiantes:
                datos.append({
                    'Nombre': estudiante['nombre'],
                    'Notas': ', '.join(map(str, estudiante['notas'])),
                    'Promedio': estudiante['promedio']
                })
            
            df = pd.DataFrame(datos)
            df.to_excel(archivo, index=False, sheet_name='Estudiantes')
            print(f"Datos guardados en {archivo}")
        except ImportError:
            print("Error: pandas no está instalado. Instala con: pip install pandas openpyxl")
        except Exception as e:
            print(f"Error al guardar Excel: {e}")
    
    def guardar_todos_formatos(self):
        """Guarda en los 4 formatos solicitados"""
        self.guardar_txt()
        self.guardar_csv()
        self.guardar_json()
        self.guardar_excel()
    
    def mostrar_estudiantes(self):
        """Muestra todos los estudiantes registrados"""
        if not self.estudiantes:
            print("No hay estudiantes registrados.")
            return
        
        print("\n" + "=" * 60)
        print("LISTA DE ESTUDIANTES REGISTRADOS")
        print("=" * 60)
        for i, estudiante in enumerate(self.estudiantes, 1):
            print(f"{i}. {estudiante['nombre']}")
            print(f"   Notas: {estudiante['notas']}")
            print(f"   Promedio: {estudiante['promedio']:.2f}")
            print()