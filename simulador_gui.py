"""
Simulador Numérico con Interfaz Gráfica (GUI)
Versión con tkinter para obtener puntos extra del proyecto
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from sympy import symbols, sympify, lambdify, diff


class SimuladorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador Numérico - UAT")
        self.root.geometry("1400x900")
        
        # Colores UAT
        self.color_azul_marino = '#003E5C'  # Azul marino UAT
        self.color_naranja = '#C8621B'      # Naranja UAT
        self.color_azul_claro = '#4A7C9E'   # Azul claro
        self.color_fondo = '#F5F5F5'        # Gris muy claro
        self.color_blanco = '#FFFFFF'
        self.color_texto = '#2C3E50'
        self.color_exito = '#27AE60'        # Verde
        self.color_error = '#E74C3C'        # Rojo
        
        self.root.configure(bg=self.color_fondo)
        
        # Variables del simulador
        self.funcion_str = None
        self.funcion = None
        self.derivada = None
        self.raiz = None
        self.metodo_raiz = None
        self.area = None
        self.metodo_integracion = None
        
        # Configurar la interfaz
        self.crear_interfaz()
        
    def crear_interfaz(self):
        """Crea todos los widgets de la interfaz"""
        
        # Configurar estilos
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar colores de los estilos
        style.configure('TFrame', background=self.color_fondo)
        style.configure('TLabel', background=self.color_fondo, foreground=self.color_texto)
        style.configure('TLabelframe', background=self.color_fondo, foreground=self.color_azul_marino)
        style.configure('TLabelframe.Label', background=self.color_fondo, 
                       foreground=self.color_azul_marino, font=('Arial', 10, 'bold'))
        
        # Frame principal con dos columnas
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar peso de las columnas
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # ============ ENCABEZADO CON LOGO UAT ============
        header_frame = tk.Frame(main_frame, bg=self.color_azul_marino, height=80)
        header_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        titulo = tk.Label(header_frame, text="🔢 SIMULADOR NUMÉRICO", 
                         font=('Arial', 20, 'bold'),
                         bg=self.color_azul_marino, fg=self.color_blanco)
        titulo.pack(side=tk.TOP, pady=5)
        
        subtitulo = tk.Label(header_frame, text="Universidad Autónoma de Tamaulipas", 
                            font=('Arial', 12),
                            bg=self.color_azul_marino, fg=self.color_naranja)
        subtitulo.pack(side=tk.TOP, pady=2)
        
        # ============ PANEL IZQUIERDO ============
        left_panel = ttk.Frame(main_frame, padding="10")
        left_panel.grid(row=1, column=0, rowspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5)
        
        # ========== Sección de Función ==========
        func_frame = ttk.LabelFrame(left_panel, text="📐 1. Función f(x)", padding="10")
        func_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(func_frame, text="f(x) =", font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky=tk.W)
        self.func_entry = ttk.Entry(func_frame, width=30, font=('Courier', 10))
        self.func_entry.grid(row=0, column=1, padx=5)
        self.func_entry.insert(0, "x**3 - 4*x + 2")
        
        btn_validar = tk.Button(func_frame, text="✓ Validar Función", 
                  command=self.validar_funcion,
                  bg=self.color_naranja, fg=self.color_blanco,
                  font=('Arial', 9, 'bold'),
                  relief=tk.FLAT, padx=10, pady=5,
                  cursor='hand2')
        btn_validar.grid(row=0, column=2, padx=5)
        
        self.func_status = tk.Label(func_frame, text="⚪ Ingrese una función", 
                                    bg=self.color_fondo, fg='gray', font=('Arial', 9))
        self.func_status.grid(row=1, column=0, columnspan=3, pady=5)
        
        # ========== Sección de Métodos de Raíz ==========
        raiz_frame = ttk.LabelFrame(left_panel, text="🎯 2. Método para Encontrar Raíz", padding="10")
        raiz_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        self.metodo_raiz_var = tk.StringVar(value="biseccion")
        
        # Configurar estilo para radiobuttons
        style.configure('TRadiobutton', background=self.color_fondo, 
                       foreground=self.color_texto, font=('Arial', 9))
        
        ttk.Radiobutton(raiz_frame, text="🔵 Bisección", variable=self.metodo_raiz_var,
                       value="biseccion", command=self.actualizar_parametros_raiz).grid(
                       row=0, column=0, sticky=tk.W, pady=2)
        ttk.Radiobutton(raiz_frame, text="🔶 Newton-Raphson", variable=self.metodo_raiz_var,
                       value="newton", command=self.actualizar_parametros_raiz).grid(
                       row=1, column=0, sticky=tk.W, pady=2)
        ttk.Radiobutton(raiz_frame, text="🔸 Secante", variable=self.metodo_raiz_var,
                       value="secante", command=self.actualizar_parametros_raiz).grid(
                       row=2, column=0, sticky=tk.W, pady=2)
        
        # Frame para parámetros dinámicos
        self.params_frame = ttk.Frame(raiz_frame)
        self.params_frame.grid(row=0, column=1, rowspan=3, padx=20, sticky=(tk.W, tk.E, tk.N))
        
        # Tolerancia y max iteraciones (comunes)
        common_frame = ttk.Frame(raiz_frame)
        common_frame.grid(row=3, column=0, columnspan=2, pady=10, sticky=(tk.W, tk.E))
        
        ttk.Label(common_frame, text="Tolerancia:").grid(row=0, column=0, sticky=tk.W)
        self.tol_entry = ttk.Entry(common_frame, width=15)
        self.tol_entry.grid(row=0, column=1, padx=5)
        self.tol_entry.insert(0, "1e-6")
        
        ttk.Label(common_frame, text="Max. Iteraciones:").grid(row=0, column=2, sticky=tk.W, padx=10)
        self.max_iter_entry = ttk.Entry(common_frame, width=15)
        self.max_iter_entry.grid(row=0, column=3, padx=5)
        self.max_iter_entry.insert(0, "100")
        
        btn_calcular_raiz = tk.Button(raiz_frame, text="🚀 Calcular Raíz", 
                  command=self.calcular_raiz,
                  bg=self.color_azul_marino, fg=self.color_blanco,
                  font=('Arial', 10, 'bold'),
                  relief=tk.FLAT, padx=15, pady=8,
                  cursor='hand2')
        btn_calcular_raiz.grid(row=4, column=0, columnspan=2, pady=10)
        
        self.raiz_result = tk.Label(raiz_frame, text="⚪ Esperando cálculo...", 
                                    bg=self.color_fondo, fg=self.color_texto, 
                                    font=('Arial', 10, 'bold'))
        self.raiz_result.grid(row=5, column=0, columnspan=2)
        
        # ========== Sección de Integración ==========
        int_frame = ttk.LabelFrame(left_panel, text="📊 3. Método de Integración", padding="10")
        int_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        self.metodo_int_var = tk.StringVar(value="trapecio")
        
        ttk.Radiobutton(int_frame, text="📦 Regla del Rectángulo", 
                       variable=self.metodo_int_var, value="rectangulo").grid(
                       row=0, column=0, sticky=tk.W, pady=2)
        ttk.Radiobutton(int_frame, text="📐 Regla del Trapecio", 
                       variable=self.metodo_int_var, value="trapecio").grid(
                       row=1, column=0, sticky=tk.W, pady=2)
        
        ttk.Label(int_frame, text="Subintervalos (n):").grid(row=0, column=1, sticky=tk.W, padx=20)
        self.n_entry = ttk.Entry(int_frame, width=15)
        self.n_entry.grid(row=0, column=2, padx=5)
        self.n_entry.insert(0, "50")
        
        btn_calcular_area = tk.Button(int_frame, text="📊 Calcular Área", 
                  command=self.calcular_area,
                  bg=self.color_azul_marino, fg=self.color_blanco,
                  font=('Arial', 10, 'bold'),
                  relief=tk.FLAT, padx=15, pady=8,
                  cursor='hand2')
        btn_calcular_area.grid(row=2, column=0, columnspan=3, pady=10)
        
        self.area_result = tk.Label(int_frame, text="⚪ Esperando cálculo...", 
                                    bg=self.color_fondo, fg=self.color_texto, 
                                    font=('Arial', 10, 'bold'))
        self.area_result.grid(row=3, column=0, columnspan=3)
        
        # ========== Botones de acción ==========
        action_frame = ttk.Frame(left_panel)
        action_frame.grid(row=4, column=0, columnspan=2, pady=20)
        
        btn_limpiar = tk.Button(action_frame, text="🔄 Limpiar Todo", 
                  command=self.limpiar,
                  bg='#95A5A6', fg=self.color_blanco,
                  font=('Arial', 9, 'bold'),
                  relief=tk.FLAT, padx=10, pady=5,
                  cursor='hand2')
        btn_limpiar.grid(row=0, column=0, padx=5)
        
        btn_graficar = tk.Button(action_frame, text="📈 Graficar", 
                  command=self.graficar,
                  bg=self.color_naranja, fg=self.color_blanco,
                  font=('Arial', 9, 'bold'),
                  relief=tk.FLAT, padx=10, pady=5,
                  cursor='hand2')
        btn_graficar.grid(row=0, column=1, padx=5)
        
        btn_salir = tk.Button(action_frame, text="❌ Salir", 
                  command=self.root.quit,
                  bg=self.color_error, fg=self.color_blanco,
                  font=('Arial', 9, 'bold'),
                  relief=tk.FLAT, padx=10, pady=5,
                  cursor='hand2')
        btn_salir.grid(row=0, column=2, padx=5)
        
        # ============ PANEL DERECHO ============
        right_panel = ttk.Frame(main_frame, padding="10")
        right_panel.grid(row=1, column=1, rowspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5)
        
        # Notebook para gráfica y log
        notebook = ttk.Notebook(right_panel)
        notebook.pack(fill=tk.BOTH, expand=True)
        
        # Configurar estilo del notebook
        style.configure('TNotebook', background=self.color_fondo)
        style.configure('TNotebook.Tab', background=self.color_azul_claro, 
                       foreground=self.color_blanco, padding=[15, 5],
                       font=('Arial', 10, 'bold'))
        style.map('TNotebook.Tab', background=[('selected', self.color_azul_marino)],
                 foreground=[('selected', self.color_blanco)])
        
        # Tab 1: Gráfica
        graph_frame = tk.Frame(notebook, bg=self.color_blanco)
        notebook.add(graph_frame, text="📈 Gráfica")
        
        # Crear figura de matplotlib
        self.fig = Figure(figsize=(8, 6), dpi=100, facecolor=self.color_blanco)
        self.ax = self.fig.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.fig, master=graph_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Tab 2: Log de iteraciones
        log_frame = tk.Frame(notebook, bg=self.color_fondo)
        notebook.add(log_frame, text="📝 Log de Iteraciones")
        
        self.log_text = scrolledtext.ScrolledText(log_frame, width=80, height=30, 
                                                   font=('Courier', 9))
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Inicializar parámetros
        self.actualizar_parametros_raiz()
        
    def actualizar_parametros_raiz(self):
        """Actualiza los campos de parámetros según el método seleccionado"""
        # Limpiar frame
        for widget in self.params_frame.winfo_children():
            widget.destroy()
        
        metodo = self.metodo_raiz_var.get()
        
        if metodo == "biseccion":
            ttk.Label(self.params_frame, text="a (límite inf.):").grid(row=0, column=0, sticky=tk.W)
            self.param1_entry = ttk.Entry(self.params_frame, width=12)
            self.param1_entry.grid(row=0, column=1, padx=5, pady=2)
            self.param1_entry.insert(0, "-3")
            
            ttk.Label(self.params_frame, text="b (límite sup.):").grid(row=1, column=0, sticky=tk.W)
            self.param2_entry = ttk.Entry(self.params_frame, width=12)
            self.param2_entry.grid(row=1, column=1, padx=5, pady=2)
            self.param2_entry.insert(0, "0")
            
        elif metodo == "newton":
            ttk.Label(self.params_frame, text="x₀ (inicial):").grid(row=0, column=0, sticky=tk.W)
            self.param1_entry = ttk.Entry(self.params_frame, width=12)
            self.param1_entry.grid(row=0, column=1, padx=5, pady=2)
            self.param1_entry.insert(0, "-2")
            
        elif metodo == "secante":
            ttk.Label(self.params_frame, text="x₀ (inicial 1):").grid(row=0, column=0, sticky=tk.W)
            self.param1_entry = ttk.Entry(self.params_frame, width=12)
            self.param1_entry.grid(row=0, column=1, padx=5, pady=2)
            self.param1_entry.insert(0, "-3")
            
            ttk.Label(self.params_frame, text="x₁ (inicial 2):").grid(row=1, column=0, sticky=tk.W)
            self.param2_entry = ttk.Entry(self.params_frame, width=12)
            self.param2_entry.grid(row=1, column=1, padx=5, pady=2)
            self.param2_entry.insert(0, "-2")
    
    def validar_funcion(self):
        """Valida y almacena la función ingresada"""
        try:
            func_str = self.func_entry.get()
            x = symbols('x')
            expr = sympify(func_str)
            self.funcion = lambdify(x, expr, modules=['numpy'])
            self.derivada = lambdify(x, diff(expr, x), modules=['numpy'])
            self.funcion_str = func_str
            
            # Probar la función
            self.funcion(1.0)
            
            self.func_status.config(text="✓ Función válida", fg=self.color_exito)
            messagebox.showinfo("✓ Éxito", "Función validada correctamente")
            
        except Exception as e:
            self.func_status.config(text=f"✗ Error: {str(e)}", fg=self.color_error)
            messagebox.showerror("✗ Error", f"Error al procesar la función:\n{str(e)}")
    
    def log(self, mensaje):
        """Agrega un mensaje al log"""
        self.log_text.insert(tk.END, mensaje + "\n")
        self.log_text.see(tk.END)
    
    def limpiar_log(self):
        """Limpia el log de iteraciones"""
        self.log_text.delete(1.0, tk.END)
    
    def calcular_raiz(self):
        """Calcula la raíz usando el método seleccionado"""
        if self.funcion is None:
            messagebox.showwarning("Advertencia", "Primero valide la función")
            return
        
        self.limpiar_log()
        self.log("="*60)
        self.log("CÁLCULO DE RAÍZ")
        self.log("="*60)
        
        try:
            metodo = self.metodo_raiz_var.get()
            tol = float(self.tol_entry.get())
            max_iter = int(self.max_iter_entry.get())
            
            if metodo == "biseccion":
                a = float(self.param1_entry.get())
                b = float(self.param2_entry.get())
                self.raiz = self.biseccion(a, b, tol, max_iter)
                self.metodo_raiz = "Bisección"
                
            elif metodo == "newton":
                x0 = float(self.param1_entry.get())
                self.raiz = self.newton_raphson(x0, tol, max_iter)
                self.metodo_raiz = "Newton-Raphson"
                
            elif metodo == "secante":
                x0 = float(self.param1_entry.get())
                x1 = float(self.param2_entry.get())
                self.raiz = self.secante(x0, x1, tol, max_iter)
                self.metodo_raiz = "Secante"
            
            if self.raiz is not None:
                self.raiz_result.config(text=f"✓ Raíz: x = {self.raiz:.8f}", fg=self.color_exito)
                self.log(f"\n✓ RAÍZ ENCONTRADA: x = {self.raiz:.8f}")
                self.log(f"✓ f({self.raiz:.8f}) = {self.funcion(self.raiz):.8e}")
            
        except ValueError as e:
            messagebox.showerror("Error", f"Error en los parámetros:\n{str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al calcular:\n{str(e)}")
    
    def biseccion(self, a, b, tol, max_iter):
        """Método de Bisección"""
        self.log(f"Método: Bisección")
        self.log(f"Intervalo: [{a}, {b}]")
        self.log(f"Tolerancia: {tol}")
        self.log(f"\n{'Iter':<6}{'a':<12}{'b':<12}{'c':<12}{'f(c)':<12}{'Error':<12}")
        self.log("-" * 66)
        
        fa = self.funcion(a)
        fb = self.funcion(b)
        
        if fa * fb > 0:
            self.log("✗ Error: f(a) y f(b) deben tener signos opuestos")
            messagebox.showerror("Error", "f(a) y f(b) deben tener signos opuestos")
            return None
        
        for i in range(max_iter):
            c = (a + b) / 2
            fc = self.funcion(c)
            error = abs(b - a)
            
            self.log(f"{i:<6}{a:<12.6f}{b:<12.6f}{c:<12.6f}{fc:<12.6e}{error:<12.6e}")
            
            if abs(fc) < tol or error < tol:
                return c
            
            if fa * fc < 0:
                b = c
                fb = fc
            else:
                a = c
                fa = fc
        
        return c
    
    def newton_raphson(self, x0, tol, max_iter):
        """Método de Newton-Raphson"""
        self.log(f"Método: Newton-Raphson")
        self.log(f"Valor inicial: x0 = {x0}")
        self.log(f"Tolerancia: {tol}")
        self.log(f"\n{'Iter':<6}{'x':<15}{'f(x)':<15}{'f\'(x)':<15}{'Error':<15}")
        self.log("-" * 66)
        
        x = x0
        
        for i in range(max_iter):
            fx = self.funcion(x)
            dfx = self.derivada(x)
            
            if abs(dfx) < 1e-12:
                self.log("✗ Error: Derivada muy cercana a cero")
                messagebox.showerror("Error", "Derivada muy cercana a cero")
                return None
            
            x_nuevo = x - fx / dfx
            error = abs(x_nuevo - x)
            
            self.log(f"{i:<6}{x:<15.6f}{fx:<15.6e}{dfx:<15.6f}{error:<15.6e}")
            
            if error < tol or abs(fx) < tol:
                return x_nuevo
            
            x = x_nuevo
        
        return x
    
    def secante(self, x0, x1, tol, max_iter):
        """Método de la Secante"""
        self.log(f"Método: Secante")
        self.log(f"Valores iniciales: x0 = {x0}, x1 = {x1}")
        self.log(f"Tolerancia: {tol}")
        self.log(f"\n{'Iter':<6}{'x0':<15}{'x1':<15}{'f(x1)':<15}{'Error':<15}")
        self.log("-" * 66)
        
        for i in range(max_iter):
            fx0 = self.funcion(x0)
            fx1 = self.funcion(x1)
            
            if abs(fx1 - fx0) < 1e-12:
                self.log("✗ Error: Denominador muy cercano a cero")
                messagebox.showerror("Error", "Denominador muy cercano a cero")
                return None
            
            x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
            error = abs(x2 - x1)
            
            self.log(f"{i:<6}{x0:<15.6f}{x1:<15.6f}{fx1:<15.6e}{error:<15.6e}")
            
            if error < tol or abs(fx1) < tol:
                return x2
            
            x0 = x1
            x1 = x2
        
        return x1
    
    def calcular_area(self):
        """Calcula el área bajo la curva"""
        if self.raiz is None:
            messagebox.showwarning("Advertencia", "Primero calcule la raíz")
            return
        
        self.log("\n" + "="*60)
        self.log("CÁLCULO DE ÁREA")
        self.log("="*60)
        
        try:
            n = int(self.n_entry.get())
            metodo = self.metodo_int_var.get()
            
            a = 0
            b = self.raiz
            
            if b < a:
                a, b = b, a
                self.log(f"⚠ Intervalo invertido: [{a:.6f}, {b:.6f}]")
            
            self.log(f"Intervalo: [0, {self.raiz:.6f}]")
            self.log(f"Subintervalos: n = {n}")
            
            if metodo == "rectangulo":
                self.area = self.rectangulo_izquierda(a, b, n)
                self.metodo_integracion = "Rectángulo"
            else:
                self.area = self.trapecio(a, b, n)
                self.metodo_integracion = "Trapecio"
            
            self.area_result.config(text=f"✓ Área: {self.area:.8f}", fg=self.color_exito)
            self.log(f"\n✓ ÁREA CALCULADA: {self.area:.8f}")
            
            # Graficar automáticamente
            self.graficar()
            
        except ValueError:
            messagebox.showerror("Error", "El número de subintervalos debe ser un entero")
        except Exception as e:
            messagebox.showerror("Error", f"Error al calcular:\n{str(e)}")
    
    def rectangulo_izquierda(self, a, b, n):
        """Regla del Rectángulo"""
        h = (b - a) / n
        self.log(f"Paso: h = {h:.6f}")
        
        suma = sum(self.funcion(a + i * h) for i in range(n))
        return h * suma
    
    def trapecio(self, a, b, n):
        """Regla del Trapecio"""
        h = (b - a) / n
        self.log(f"Paso: h = {h:.6f}")
        
        suma = self.funcion(a) + self.funcion(b)
        suma += 2 * sum(self.funcion(a + i * h) for i in range(1, n))
        
        return (h / 2) * suma
    
    def graficar(self):
        """Genera la gráfica"""
        if self.funcion is None:
            messagebox.showwarning("Advertencia", "Primero valide la función")
            return
        
        self.ax.clear()
        
        try:
            # Determinar rango de graficación
            if self.raiz is not None:
                x_min = min(0, self.raiz) - 1
                x_max = max(0, self.raiz) + 1
            else:
                x_min, x_max = -5, 5
            
            # Generar puntos para la función
            x_plot = np.linspace(x_min, x_max, 1000)
            y_plot = self.funcion(x_plot)
            
            # Graficar la función con colores UAT
            self.ax.plot(x_plot, y_plot, color=self.color_azul_marino, linewidth=2.5, 
                        label=f'f(x) = {self.funcion_str}')
            self.ax.axhline(y=0, color='#34495E', linestyle='-', linewidth=1)
            self.ax.axvline(x=0, color='#34495E', linestyle='-', linewidth=1)
            self.ax.grid(True, alpha=0.2, linestyle='--', color='gray')
            
            # Marcar la raíz
            if self.raiz is not None:
                self.ax.plot(self.raiz, self.funcion(self.raiz), 'o', color=self.color_naranja, 
                           markersize=12, label=f'Raíz: x = {self.raiz:.4f}', zorder=5,
                           markeredgecolor=self.color_azul_marino, markeredgewidth=2)
                self.ax.axvline(x=self.raiz, color=self.color_naranja, linestyle='--', 
                               alpha=0.6, linewidth=2)
            
            # Dibujar área
            if self.area is not None:
                a = 0
                b = self.raiz
                if b < a:
                    a, b = b, a
                
                n = int(self.n_entry.get())
                x_area = np.linspace(a, b, n + 1)
                y_area = self.funcion(x_area)
                
                self.ax.fill_between(x_area, 0, y_area, alpha=0.25, color=self.color_azul_claro,
                                    label=f'Área ≈ {self.area:.4f}')
            
            # Título y etiquetas
            titulo = f'Simulador Numérico - UAT'
            if self.metodo_raiz:
                titulo += f'\nMétodo: {self.metodo_raiz}'
            if self.metodo_integracion:
                titulo += f' | Integración: {self.metodo_integracion}'
            
            self.ax.set_title(titulo, fontsize=13, fontweight='bold', 
                            color=self.color_azul_marino, pad=15)
            self.ax.set_xlabel('x', fontsize=11, fontweight='bold', color=self.color_texto)
            self.ax.set_ylabel('f(x)', fontsize=11, fontweight='bold', color=self.color_texto)
            self.ax.legend(loc='best', fontsize=9, framealpha=0.95, 
                         edgecolor=self.color_azul_marino, fancybox=True)
            
            self.canvas.draw()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al graficar:\n{str(e)}")
    
    def limpiar(self):
        """Limpia todos los resultados"""
        self.raiz = None
        self.area = None
        self.metodo_raiz = None
        self.metodo_integracion = None
        
        self.raiz_result.config(text="⚪ Esperando cálculo...", fg=self.color_texto)
        self.area_result.config(text="⚪ Esperando cálculo...", fg=self.color_texto)
        self.func_status.config(text="⚪ Ingrese una función", fg='gray')
        self.limpiar_log()
        
        self.ax.clear()
        self.ax.text(0.5, 0.5, '🔢 Simulador Numérico - UAT\n\nGráfica vacía\nCalcule una raíz para visualizar', 
                    ha='center', va='center', transform=self.ax.transAxes,
                    fontsize=13, color=self.color_azul_marino, fontweight='bold')
        self.canvas.draw()
        
        messagebox.showinfo("ℹ Info", "Todos los resultados han sido limpiados")


def main():
    """Función principal"""
    root = tk.Tk()
    app = SimuladorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
