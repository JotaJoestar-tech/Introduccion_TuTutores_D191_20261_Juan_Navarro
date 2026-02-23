"""Vista de estudiante del sistema"""

import tkinter as tk
from tkinter import ttk
from datos_prueba import usuarios, cursos, calificaciones, tutorias

class VistaEstudiante:
    def __init__(self, root, usuario_login):
        self.root = root
        self.usuario_login = usuario_login
        self.root.title(f"Sistema TuTutores - Estudiante ({usuario_login['nombre']})")
        self.root.geometry("600x500")
        
        # Frame principal
        main_frame = ttk.Frame(root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Bienvenida
        bienvenida = ttk.Label(
            main_frame,
            text=f"Bienvenido {usuario_login['nombre']}",
            font=('Arial', 14, 'bold')
        )
        bienvenida.pack(pady=10)
        
        # Notebook para pestañas
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Pestaña: Mis Cursos
        self.tab_cursos = ttk.Frame(notebook, padding="10")
        notebook.add(self.tab_cursos, text="Mis Cursos")
        self.cargar_cursos()
        
        # Pestaña: Calificaciones
        self.tab_calificaciones = ttk.Frame(notebook, padding="10")
        notebook.add(self.tab_calificaciones, text="Calificaciones")
        self.cargar_calificaciones()
        
        # Pestaña: Mis Tutorías
        self.tab_tutorias = ttk.Frame(notebook, padding="10")
        notebook.add(self.tab_tutorias, text="Mis Tutorías")
        self.cargar_tutorias()
        
        # Pestaña: Mi Perfil
        self.tab_perfil = ttk.Frame(notebook, padding="10")
        notebook.add(self.tab_perfil, text="Mi Perfil")
        self.cargar_perfil()
        
        # Botón Cerrar Sesión
        btn_logout = ttk.Button(
            main_frame,
            text="Cerrar Sesión",
            command=lambda: self.root.destroy()
        )
        btn_logout.pack(pady=10)
    
    def cargar_cursos(self):
        """Carga los cursos del estudiante"""
        titulo = ttk.Label(self.tab_cursos, text="Mis Cursos Actuales", font=('Arial', 12, 'bold'))
        titulo.pack(anchor=tk.W, pady=5)
        
        # Encontrar cursos del estudiante
        mis_cursos = []
        for codigo, datos_curso in cursos.items():
            if self.usuario_login['usuario'] in datos_curso['estudiantes']:
                mis_cursos.append((codigo, datos_curso))
        
        if not mis_cursos:
            ttk.Label(self.tab_cursos, text="No estás inscrito en cursos").pack()
            return
        
        # Tabla de cursos
        columns = ('Código', 'Nombre', 'Docente', 'Créditos')
        tree = ttk.Treeview(self.tab_cursos, columns=columns, height=6, show='headings')
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        
        # Agregar datos
        for codigo, datos in mis_cursos:
            docente_nombre = usuarios[datos['docente']]['nombre']
            tree.insert('', 'end', values=(
                codigo,
                datos['nombre'],
                docente_nombre,
                datos['creditos']
            ))
        
        tree.pack(fill=tk.BOTH, expand=True, pady=10)
    
    def cargar_calificaciones(self):
        """Carga las calificaciones del estudiante"""
        titulo = ttk.Label(self.tab_calificaciones, text="Mis Calificaciones", font=('Arial', 12, 'bold'))
        titulo.pack(anchor=tk.W, pady=5)
        
        mis_calificaciones = calificaciones.get(self.usuario_login['usuario'], {})
        
        if not mis_calificaciones:
            ttk.Label(self.tab_calificaciones, text="No hay calificaciones registradas").pack()
            return
        
        # Tabla de calificaciones
        columns = ('Curso', 'Nombre del Curso', 'Calificación')
        tree = ttk.Treeview(self.tab_calificaciones, columns=columns, height=6, show='headings')
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)
        
        # Agregar datos
        for codigo_curso, calificacion in mis_calificaciones.items():
            nombre_curso = cursos[codigo_curso]['nombre']
            tree.insert('', 'end', values=(
                codigo_curso,
                nombre_curso,
                calificacion
            ))
        
        tree.pack(fill=tk.BOTH, expand=True, pady=10)
    
    def cargar_tutorias(self):
        """Carga las tutorías del estudiante"""
        titulo = ttk.Label(self.tab_tutorias, text="Mis Tutorías", font=('Arial', 12, 'bold'))
        titulo.pack(anchor=tk.W, pady=5)
        
        # Encontrar tutorías del estudiante
        mis_tutorias = [t for t in tutorias.values() if t['estudiante'] == self.usuario_login['usuario']]
        
        if not mis_tutorias:
            ttk.Label(self.tab_tutorias, text="No hay tutorías programadas").pack()
            return
        
        # Tabla de tutorías
        columns = ('Docente', 'Fecha', 'Tema')
        tree = ttk.Treeview(self.tab_tutorias, columns=columns, height=6, show='headings')
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)
        
        # Agregar datos
        for tutorica in mis_tutorias:
            docente_nombre = usuarios[tutorica['docente']]['nombre']
            tree.insert('', 'end', values=(
                docente_nombre,
                tutorica['fecha'],
                tutorica['tema']
            ))
        
        tree.pack(fill=tk.BOTH, expand=True, pady=10)
    
    def cargar_perfil(self):
        """Carga el perfil del estudiante"""
        datos_usuario = usuarios[self.usuario_login['usuario']]
        
        info_frame = ttk.LabelFrame(self.tab_perfil, text="Información Personal", padding="10")
        info_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        info_data = [
            ('Nombre:', datos_usuario['nombre']),
            ('Email:', datos_usuario['email']),
            ('Matrícula:', datos_usuario['matricula']),
            ('Rol:', datos_usuario['rol'].capitalize())
        ]
        
        for label, valor in info_data:
            frame = ttk.Frame(info_frame)
            frame.pack(fill=tk.X, pady=5)
            ttk.Label(frame, text=label, font=('Arial', 10, 'bold'), width=15).pack(side=tk.LEFT)
            ttk.Label(frame, text=valor, font=('Arial', 10)).pack(side=tk.LEFT, padx=10)
