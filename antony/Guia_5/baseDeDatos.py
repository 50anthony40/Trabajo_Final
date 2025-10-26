import sqlite3
import pandas as pd
from datetime import datetime, timedelta

class BaseDatosAcademica:
    def __init__(self, nombre_db="academia.db"):
        self.nombre_db = nombre_db
        self.crear_tablas()
        self.insertar_datos()
    
    def crear_tablas(self):
        conexion = sqlite3.connect(self.nombre_db)
        cursor = conexion.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS estudiantes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                codigo TEXT UNIQUE NOT NULL,
                nombre TEXT NOT NULL,
                carrera TEXT NOT NULL,
                semestre INTEGER NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS materias (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                estudiante_id INTEGER NOT NULL,
                nombre TEXT NOT NULL,
                docente TEXT NOT NULL,
                creditos INTEGER NOT NULL,
                FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS examenes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                materia_id INTEGER NOT NULL,
                parcial INTEGER NOT NULL,
                nota REAL NOT NULL,
                fecha TEXT NOT NULL,
                FOREIGN KEY (materia_id) REFERENCES materias(id)
            )
        ''')
        
        conexion.commit()
        conexion.close()
    
    def insertar_datos(self):
        conexion = sqlite3.connect(self.nombre_db)
        cursor = conexion.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM estudiantes")
        if cursor.fetchone()[0] == 0:
            estudiante_id = self.insertar_estudiante(
                "2025000540", 
                "Anthony Mayoria", 
                "Ingeniería de Sistemas", 
                2
            )
            
            materias = [
                ("Lenguaje de Programación I", "Dely Lazo", 4),
                ("Estructuras Discretas", "Carlo Corrales", 5),
                ("Física", "Jorge Mamani", 4),
                ("Cálculo", "Mary Dueñas", 6)
            ]
            
            fecha_base = datetime(2025, 10, 27)
            
            for i, (materia, docente, creditos) in enumerate(materias):
                materia_id = self.insertar_materia(estudiante_id, materia, docente, creditos)
                
                for parcial in [1, 2]:
                    fecha_examen = fecha_base + timedelta(days=i)
                    nota = [15.5, 16.0, 14.5, 17.0][i] + parcial * 0.5
                    self.insertar_examen(materia_id, parcial, nota, fecha_examen.strftime("%Y-%m-%d"))
        
        conexion.close()
    
    def insertar_estudiante(self, codigo, nombre, carrera, semestre):
        conexion = sqlite3.connect(self.nombre_db)
        cursor = conexion.cursor()
        cursor.execute('''
            INSERT INTO estudiantes (codigo, nombre, carrera, semestre)
            VALUES (?, ?, ?, ?)
        ''', (codigo, nombre, carrera, semestre))
        conexion.commit()
        conexion.close()
        return cursor.lastrowid
    
    def insertar_materia(self, estudiante_id, nombre, docente, creditos):
        conexion = sqlite3.connect(self.nombre_db)
        cursor = conexion.cursor()
        cursor.execute('''
            INSERT INTO materias (estudiante_id, nombre, docente, creditos)
            VALUES (?, ?, ?, ?)
        ''', (estudiante_id, nombre, docente, creditos))
        conexion.commit()
        conexion.close()
        return cursor.lastrowid
    
    def insertar_examen(self, materia_id, parcial, nota, fecha):
        conexion = sqlite3.connect(self.nombre_db)
        cursor = conexion.cursor()
        cursor.execute('''
            INSERT INTO examenes (materia_id, parcial, nota, fecha)
            VALUES (?, ?, ?, ?)
        ''', (materia_id, parcial, nota, fecha))
        conexion.commit()
        conexion.close()
    
    def generar_excel(self):
        conexion = sqlite3.connect(self.nombre_db)
        
        consulta = '''
        SELECT 
            e.codigo, e.nombre, e.carrera, e.semestre,
            m.nombre as materia, m.docente, m.creditos,
            ex.parcial, ex.nota, ex.fecha
        FROM estudiantes e
        JOIN materias m ON e.id = m.estudiante_id
        JOIN examenes ex ON m.id = ex.materia_id
        ORDER BY e.codigo, m.nombre, ex.parcial
        '''
        
        df = pd.read_sql_query(consulta, conexion)
        
        with pd.ExcelWriter('registro_academico.xlsx', engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Calificaciones', index=False)
            
            resumen = '''
            SELECT 
                m.nombre as materia,
                m.docente,
                AVG(ex.nota) as promedio,
                COUNT(ex.parcial) as examenes_rendidos
            FROM materias m
            JOIN examenes ex ON m.id = ex.materia_id
            GROUP BY m.nombre, m.docente
            '''
            
            df_resumen = pd.read_sql_query(resumen, conexion)
            df_resumen.to_excel(writer, sheet_name='Resumen', index=False)
        
        conexion.close()
        print("Excel generado: 'registro_academico.xlsx'")
    
    def mostrar_datos(self):
        conexion = sqlite3.connect(self.nombre_db)
        cursor = conexion.cursor()
        
        print("\nDATOS DEL ESTUDIANTE:")
        cursor.execute("SELECT * FROM estudiantes")
        estudiante = cursor.fetchone()
        print(f"Código: {estudiante[1]}, Nombre: {estudiante[2]}")
        print(f"Carrera: {estudiante[3]}, Semestre: {estudiante[4]}")
        
        print("\nMATERIAS Y CALIFICACIONES:")
        cursor.execute('''
            SELECT m.nombre, m.docente, e.parcial, e.nota, e.fecha
            FROM materias m
            JOIN examenes e ON m.id = e.materia_id
            ORDER BY m.nombre, e.parcial
        ''')
        
        for materia, docente, parcial, nota, fecha in cursor.fetchall():
            print(f"{materia} - {docente}: Parcial {parcial} = {nota} ({fecha})")
        
        print("\nPROMEDIOS:")
        cursor.execute('''
            SELECT m.nombre, AVG(e.nota) as promedio
            FROM materias m
            JOIN examenes e ON m.id = e.materia_id
            GROUP BY m.nombre
        ''')
        
        for materia, promedio in cursor.fetchall():
            print(f"{materia}: {promedio:.2f}")
        
        conexion.close()

if __name__ == "__main__":
    db = BaseDatosAcademica()
    db.mostrar_datos()
    db.generar_excel()