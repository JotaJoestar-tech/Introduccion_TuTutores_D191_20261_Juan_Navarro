"""Módulo de autenticación y login del sistema"""

import tkinter as tk
from tkinter import ttk, messagebox
from datos_prueba import usuarios

class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema TuTutores - Login")
        self.root.geometry("400x300")
        self.root.resizable(False, False)
        self.usuario_actual = None
        
        # Frame principal
        main_frame = ttk.Frame(root, padding="20")
        main_frame.pack(expand=True, fill=tk.BOTH)
        
        # Título
        titulo = ttk.Label(main_frame, text="Sistema TuTutores", font=('Arial', 18, 'bold'))
        titulo.pack(pady=10)
        
        # Label usuario
        ttk.Label(main_frame, text="Usuario:").pack(anchor=tk.W, pady=(20, 5))
        
        # Input usuario
        self.entrada_usuario = ttk.Entry(main_frame, width=40)
        self.entrada_usuario.pack(pady=5)
        self.entrada_usuario.focus()
        
        # Label contraseña
        ttk.Label(main_frame, text="Contraseña:").pack(anchor=tk.W, pady=(10, 5))
        
        # Input contraseña
        self.entrada_password = ttk.Entry(main_frame, width=40, show="*")
        self.entrada_password.pack(pady=5)
        
        # Vinculación de la tecla Enter
        self.entrada_usuario.bind("<Return>", lambda e: self.validar_login())
        self.entrada_password.bind("<Return>", lambda e: self.validar_login())
        
        # Botón Login
        btn_login = ttk.Button(main_frame, text="Iniciar Sesión", command=self.validar_login)
        btn_login.pack(pady=20, ipadx=20)
        
        # Información de datos de prueba
        info_frame = ttk.LabelFrame(main_frame, text="Datos de Prueba", padding="10")
        info_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        info_text = tk.Text(info_frame, height=6, width=40, wrap=tk.WORD, font=('Arial', 8))
        info_text.pack(fill=tk.BOTH, expand=True)
        
        info_content = """Estudiante: est001 / Contraseña: 1234
Docente: doc001 / Contraseña: 1234
Admin: admin / Contraseña: 1234
"""
        info_text.insert(1.0, info_content)
        info_text.config(state=tk.DISABLED)
    
    def validar_login(self):
        """Valida las credenciales del usuario"""
        usuario = self.entrada_usuario.get().strip()
        password = self.entrada_password.get()
        
        if not usuario or not password:
            messagebox.showerror("Error", "Por favor completa todos los campos")
            return
        
        if usuario in usuarios:
            if usuarios[usuario]['password'] == password:
                self.usuario_actual = {
                    'usuario': usuario,
                    'rol': usuarios[usuario]['rol'],
                    'nombre': usuarios[usuario]['nombre']
                }
                messagebox.showinfo("Éxito", f"¡Bienvenido {usuarios[usuario]['nombre']}!")
                return True
            else:
                messagebox.showerror("Error", "Contraseña incorrecta")
        else:
            messagebox.showerror("Error", "Usuario no existe")
        
        return False
    
    def obtener_usuario_actual(self):
        """Retorna los datos del usuario autenticado"""
        return self.usuario_actual
