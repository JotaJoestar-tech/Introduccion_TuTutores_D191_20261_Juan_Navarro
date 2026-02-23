"""Vista de docente del sistema"""

import tkinter as tk
from tkinter import ttk
from datos_prueba import usuarios, cursos, calificaciones, tutorias

class VistaDocente:
    def __init__(self, root, usuario_login):
        self.root = root
        self.usuario_login = usuario_login
        self.root.title(f"Sistema TuTutores - Docente ({usuario_login['nombre']})")
        self.root.geometry("700x550")
        
        # Frame principal
        main_frame = ttk.Frame(root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Bienvenida
        bienvenida = ttk.Label(
            main_frame,
            text=f"Bienvenido Dr./Dra. {usuario_login['nombre']}",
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
        
        # Pestaña: Estudiantes
        self.tab_estudiantes = ttk.Frame(notebook, padding="10")
        notebook.add(self.tab_estudiantes, text="Mis Estudiantes")
        self.cargar_estudiantes()
        
        # Pestaña: Calificaciones
        self.tab_calificaciones = ttk.Frame(notebook, padding="10")
        notebook.add(self.tab_calificaciones, text="Calificaciones")
        self.cargar_calificaciones()
        
        # Pestaña: Tutorías Programadas
        self.tab_tutorias = ttk.Frame(notebook, padding="10")
        notebook.add(self.tab_tutorias, text="Tutorías")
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
        """Carga los cursos del docente"""
        titulo = ttk.Label(self.tab_cursos, text="Cursos Impartidos", font=('Arial', 12, 'bold'))
        titulo.pack(anchor=tk.W, pady=5)
        
        # Encontrar cursos del docente
        mis_cursos = []
        for codigo, datos_curso in cursos.items():
            if datos_curso['docente'] == self.usuario_login['usuario']:
                mis_cursos.append((codigo, datos_curso))
        
        if not mis_cursos:
            ttk.Label(self.tab_cursos, text="No hay cursos asignados").pack()
            return
        
        # Tabla de cursos
        columns = ('Código', 'Nombre', 'Estudiantes', 'Créditos')
        tree = ttk.Treeview(self.tab_cursos, columns=columns, height=6, show='headings')
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)
        
        # Agregar datos
        for codigo, datos in mis_cursos:
            tree.insert('', 'end', values=(
                codigo,
                datos['nombre'],
                len(datos['estudiantes']),
                datos['creditos']
            ))
        
        tree.pack(fill=tk.BOTH, expand=True, pady=10)
    
    def cargar_estudiantes(self):
        """Carga los estudiantes del docente"""
        titulo = ttk.Label(self.tab_estudiantes, text="Mis Estudiantes", font=('Arial', 12, 'bold'))
        titulo.pack(anchor=tk.W, pady=5)
        
        # Encontrar estudiantes del docente
        estudiantes_set = set()
        for codigo, datos_curso in cursos.items():
            if datos_curso['docente'] == self.usuario_login['usuario']:
                estudiantes_set.update(datos_curso['estudiantes'])
        
        if not estudiantes_set:
            ttk.Label(self.tab_estudiantes, text="No hay estudiantes asignados").pack()
            return
        
        # Tabla de estudiantes
        columns = ('Usuario', 'Nombre', 'Email', 'Matrícula')
        tree = ttk.Treeview(self.tab_estudiantes, columns=columns, height=8, show='headings')
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)
        
        # Agregar datos
        for est_usuario in sorted(estudiantes_set):
            datos = usuarios[est_usuario]
            tree.insert('', 'end', values=(
                est_usuario,
                datos['nombre'],
                datos['email'],
                datos['matricula']
            ))
        
        tree.pack(fill=tk.BOTH, expand=True, pady=10)
    
    def cargar_calificaciones(self):
        """Carga las calificaciones para registrar"""
        titulo = ttk.Label(self.tab_calificaciones, text="Gestionar Calificaciones", font=('Arial', 12, 'bold'))
        titulo.pack(anchor=tk.W, pady=5)
        
        # Encontrar estudiantes del docente
        estudiantes_set = set()
        for codigo, datos_curso in cursos.items():
            if datos_curso['docente'] == self.usuario_login['usuario']:
                estudiantes_set.update(datos_curso['estudiantes'])
        
        if not estudiantes_set:
            ttk.Label(self.tab_calificaciones, text="No hay estudiantes para calificar").pack()
            return
        
        # Tabla de estudiantes con calificaciones
        columns = ('Usuario', 'Nombre', 'Calificación Actual')
        tree = ttk.Treeview(self.tab_calificaciones, columns=columns, height=8, show='headings')
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=200)
        
        # Agregar datos
        for est_usuario in sorted(estudiantes_set):
            datos = usuarios[est_usuario]
            cal = calificaciones.get(est_usuario, {})
            cal_actual = ', '.join([f"{k}: {v}" for k, v in cal.items()]) or "Sin calificación"
            tree.insert('', 'end', values=(
                est_usuario,
                datos['nombre'],
                cal_actual
            ))
        
        tree.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Nota
        nota = ttk.Label(self.tab_calificaciones, text="Nota: Para editar calificaciones, contacta al administrador",
                         font=('Arial', 9, 'italic'))
        nota.pack(pady=10)
    
    def cargar_tutorias(self):
        """Carga las tutorías programadas del docente"""
        titulo = ttk.Label(self.tab_tutorias, text="Tutorías Programadas", font=('Arial', 12, 'bold'))
        titulo.pack(anchor=tk.W, pady=5)
        
        # Encontrar tutorías del docente
        mis_tutorias = [t for t in tutorias.values() if t['docente'] == self.usuario_login['usuario']]
        
        if not mis_tutorias:
            ttk.Label(self.tab_tutorias, text="No hay tutorías programadas").pack()
            return
        
        # Tabla de tutorías
        columns = ('Estudiante', 'Fecha', 'Tema')
        tree = ttk.Treeview(self.tab_tutorias, columns=columns, height=6, show='headings')
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=200)
        
        # Agregar datos
        for tutorica in mis_tutorias:
            estudiante_nombre = usuarios[tutorica['estudiante']]['nombre']
            tree.insert('', 'end', values=(
                estudiante_nombre,
                tutorica['fecha'],
                tutorica['tema']
            ))
        
        tree.pack(fill=tk.BOTH, expand=True, pady=10)
    
    def cargar_perfil(self):
        """Carga el perfil del docente"""
        datos_usuario = usuarios[self.usuario_login['usuario']]
        
        info_frame = ttk.LabelFrame(self.tab_perfil, text="Información Personal", padding="10")
        info_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        info_data = [
            ('Nombre:', datos_usuario['nombre']),
            ('Email:', datos_usuario['email']),
            ('Departamento:', datos_usuario['departamento']),
            ('Rol:', datos_usuario['rol'].capitalize())
        ]
        
        for label, valor in info_data:
            frame = ttk.Frame(info_frame)
            frame.pack(fill=tk.X, pady=5)
            ttk.Label(frame, text=label, font=('Arial', 10, 'bold'), width=20).pack(side=tk.LEFT)
            ttk.Label(frame, text=valor, font=('Arial', 10)).pack(side=tk.LEFT, padx=10)
