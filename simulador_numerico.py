"""
Simulador Numérico - Cálculo de Raíces e Integración
Proyecto que combina métodos numéricos para encontrar raíces 
y calcular áreas bajo la curva
"""

import numpy as np
import matplotlib.pyplot as plt
from sympy import symbols, sympify, lambdify, diff


class SimuladorNumerico:
    def __init__(self):
        self.funcion_str = None
        self.funcion = None
        self.derivada = None
        self.raiz = None
        self.metodo_raiz = None
        self.metodo_integracion = None
        self.area = None
        
    def ingresar_funcion(self):
        """Solicita al usuario que ingrese una función"""
        print("\n" + "="*50)
        print("INGRESO DE FUNCIÓN")
        print("="*50)
        print("Ingrese la función f(x) usando notación Python")
        print("Ejemplos: x**3 - 4*x + 2, sin(x) - x/2, exp(x) - 3")
        print("Operaciones disponibles: +, -, *, /, **, sin, cos, tan, exp, log, sqrt")
        
        while True:
            try:
                self.funcion_str = input("\nf(x) = ")
                x = symbols('x')
                expr = sympify(self.funcion_str)
                self.funcion = lambdify(x, expr, modules=['numpy'])
                self.derivada = lambdify(x, diff(expr, x), modules=['numpy'])
                
                # Prueba la función
                self.funcion(1.0)
                print("✓ Función ingresada correctamente")
                return True
            except Exception as e:
                print(f"✗ Error al procesar la función: {e}")
                print("Por favor, intente de nuevo.")
    
    def biseccion(self, a, b, tol=1e-6, max_iter=100):
        """Método de Bisección para encontrar raíces"""
        print(f"\n--- Método de Bisección ---")
        print(f"Intervalo: [{a}, {b}]")
        print(f"Tolerancia: {tol}")
        print(f"Máximo de iteraciones: {max_iter}")
        
        fa = self.funcion(a)
        fb = self.funcion(b)
        
        if fa * fb > 0:
            print("✗ Error: f(a) y f(b) deben tener signos opuestos")
            return None
        
        iteracion = 0
        print(f"\n{'Iter':<6}{'a':<12}{'b':<12}{'c':<12}{'f(c)':<12}{'Error':<12}")
        print("-" * 66)
        
        while iteracion < max_iter:
            c = (a + b) / 2
            fc = self.funcion(c)
            error = abs(b - a)
            
            print(f"{iteracion:<6}{a:<12.6f}{b:<12.6f}{c:<12.6f}{fc:<12.6f}{error:<12.6f}")
            
            if abs(fc) < tol or error < tol:
                print(f"\n✓ Raíz encontrada: x = {c:.8f}")
                print(f"✓ f({c:.8f}) = {fc:.8e}")
                print(f"✓ Iteraciones: {iteracion + 1}")
                return c
            
            if fa * fc < 0:
                b = c
                fb = fc
            else:
                a = c
                fa = fc
            
            iteracion += 1
        
        print(f"\n⚠ Máximo de iteraciones alcanzado")
        print(f"Aproximación final: x = {c:.8f}")
        return c
    
    def newton_raphson(self, x0, tol=1e-6, max_iter=100):
        """Método de Newton-Raphson para encontrar raíces"""
        print(f"\n--- Método de Newton-Raphson ---")
        print(f"Valor inicial: x0 = {x0}")
        print(f"Tolerancia: {tol}")
        print(f"Máximo de iteraciones: {max_iter}")
        
        x = x0
        iteracion = 0
        
        print(f"\n{'Iter':<6}{'x':<15}{'f(x)':<15}{'f\'(x)':<15}{'Error':<15}")
        print("-" * 66)
        
        while iteracion < max_iter:
            fx = self.funcion(x)
            dfx = self.derivada(x)
            
            if abs(dfx) < 1e-12:
                print("✗ Error: Derivada muy cercana a cero")
                return None
            
            x_nuevo = x - fx / dfx
            error = abs(x_nuevo - x)
            
            print(f"{iteracion:<6}{x:<15.6f}{fx:<15.6e}{dfx:<15.6f}{error:<15.6e}")
            
            if error < tol or abs(fx) < tol:
                print(f"\n✓ Raíz encontrada: x = {x_nuevo:.8f}")
                print(f"✓ f({x_nuevo:.8f}) = {self.funcion(x_nuevo):.8e}")
                print(f"✓ Iteraciones: {iteracion + 1}")
                return x_nuevo
            
            x = x_nuevo
            iteracion += 1
        
        print(f"\n⚠ Máximo de iteraciones alcanzado")
        print(f"Aproximación final: x = {x:.8f}")
        return x
    
    def secante(self, x0, x1, tol=1e-6, max_iter=100):
        """Método de la Secante para encontrar raíces"""
        print(f"\n--- Método de la Secante ---")
        print(f"Valores iniciales: x0 = {x0}, x1 = {x1}")
        print(f"Tolerancia: {tol}")
        print(f"Máximo de iteraciones: {max_iter}")
        
        iteracion = 0
        
        print(f"\n{'Iter':<6}{'x0':<15}{'x1':<15}{'f(x1)':<15}{'Error':<15}")
        print("-" * 66)
        
        while iteracion < max_iter:
            fx0 = self.funcion(x0)
            fx1 = self.funcion(x1)
            
            if abs(fx1 - fx0) < 1e-12:
                print("✗ Error: Denominador muy cercano a cero")
                return None
            
            x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
            error = abs(x2 - x1)
            
            print(f"{iteracion:<6}{x0:<15.6f}{x1:<15.6f}{fx1:<15.6e}{error:<15.6e}")
            
            if error < tol or abs(fx1) < tol:
                print(f"\n✓ Raíz encontrada: x = {x2:.8f}")
                print(f"✓ f({x2:.8f}) = {self.funcion(x2):.8e}")
                print(f"✓ Iteraciones: {iteracion + 1}")
                return x2
            
            x0 = x1
            x1 = x2
            iteracion += 1
        
        print(f"\n⚠ Máximo de iteraciones alcanzado")
        print(f"Aproximación final: x = {x1:.8f}")
        return x1
    
    def rectangulo_izquierda(self, a, b, n):
        """Regla del Rectángulo (punto izquierdo)"""
        print(f"\n--- Regla del Rectángulo (Izquierda) ---")
        print(f"Intervalo: [{a}, {b}]")
        print(f"Subintervalos: n = {n}")
        
        h = (b - a) / n
        print(f"Paso: h = {h:.6f}")
        
        suma = 0
        for i in range(n):
            xi = a + i * h
            suma += self.funcion(xi)
        
        area = h * suma
        
        print(f"\n✓ Área aproximada: {area:.8f}")
        return area
    
    def trapecio(self, a, b, n):
        """Regla del Trapecio"""
        print(f"\n--- Regla del Trapecio ---")
        print(f"Intervalo: [{a}, {b}]")
        print(f"Subintervalos: n = {n}")
        
        h = (b - a) / n
        print(f"Paso: h = {h:.6f}")
        
        suma = self.funcion(a) + self.funcion(b)
        
        for i in range(1, n):
            xi = a + i * h
            suma += 2 * self.funcion(xi)
        
        area = (h / 2) * suma
        
        print(f"\n✓ Área aproximada: {area:.8f}")
        return area
    
    def graficar(self, a, b, n, metodo_integracion):
        """Grafica la función, la raíz y el área bajo la curva"""
        fig, ax = plt.subplots(figsize=(12, 7))
        
        # Generar puntos para la función
        x_plot = np.linspace(min(a - 1, -1), max(b + 1, 5), 1000)
        y_plot = self.funcion(x_plot)
        
        # Graficar la función
        ax.plot(x_plot, y_plot, 'b-', linewidth=2, label=f'f(x) = {self.funcion_str}')
        ax.axhline(y=0, color='k', linestyle='-', linewidth=0.5)
        ax.axvline(x=0, color='k', linestyle='-', linewidth=0.5)
        ax.grid(True, alpha=0.3)
        
        # Marcar la raíz
        if self.raiz is not None:
            ax.plot(self.raiz, self.funcion(self.raiz), 'ro', markersize=10, 
                   label=f'Raíz: x = {self.raiz:.4f}', zorder=5)
            ax.axvline(x=self.raiz, color='r', linestyle='--', alpha=0.5)
        
        # Dibujar el área bajo la curva
        h = (b - a) / n
        
        if metodo_integracion == 'rectangulo':
            for i in range(n):
                xi = a + i * h
                yi = self.funcion(xi)
                if yi >= 0:
                    ax.add_patch(plt.Rectangle((xi, 0), h, yi, 
                                               fill=True, alpha=0.3, 
                                               edgecolor='green', facecolor='lightgreen'))
                else:
                    ax.add_patch(plt.Rectangle((xi, yi), h, -yi, 
                                               fill=True, alpha=0.3, 
                                               edgecolor='green', facecolor='lightgreen'))
        
        elif metodo_integracion == 'trapecio':
            x_trap = np.linspace(a, b, n + 1)
            y_trap = self.funcion(x_trap)
            ax.fill_between(x_trap, 0, y_trap, alpha=0.3, color='lightblue', 
                           label=f'Área ≈ {self.area:.4f}')
            
            # Dibujar los trapecios
            for i in range(n):
                xi = x_trap[i]
                xi1 = x_trap[i + 1]
                yi = y_trap[i]
                yi1 = y_trap[i + 1]
                ax.plot([xi, xi1], [yi, yi1], 'g-', linewidth=1, alpha=0.7)
        
        # Configurar título y etiquetas
        ax.set_xlabel('x', fontsize=12)
        ax.set_ylabel('f(x)', fontsize=12)
        ax.set_title(f'Simulador Numérico\nMétodo de Raíz: {self.metodo_raiz} | ' + 
                    f'Método de Integración: {metodo_integracion.capitalize()}\n' +
                    f'Raíz: x = {self.raiz:.6f} | Área: {self.area:.6f}', 
                    fontsize=14, fontweight='bold')
        ax.legend(loc='best', fontsize=10)
        
        plt.tight_layout()
        plt.show()
    
    def menu_principal(self):
        """Menú principal del programa"""
        while True:
            print("\n" + "="*50)
            print("        SIMULADOR NUMÉRICO")
            print("="*50)
            print("1. Elegir método para encontrar la raíz")
            print("2. Elegir método para integrar")
            print("0. Salir")
            print("="*50)
            
            opcion = input("Seleccione una opción: ")
            
            if opcion == '1':
                self.menu_raices()
            elif opcion == '2':
                self.menu_integracion()
            elif opcion == '0':
                print("\n¡Gracias por usar el Simulador Numérico!")
                break
            else:
                print("✗ Opción no válida. Intente de nuevo.")
    
    def menu_raices(self):
        """Menú para seleccionar método de búsqueda de raíces"""
        if self.funcion is None:
            self.ingresar_funcion()
        
        print("\n" + "="*50)
        print("MÉTODOS PARA ENCONTRAR RAÍCES")
        print("="*50)
        print("1. Bisección")
        print("2. Newton-Raphson")
        print("3. Secante")
        print("0. Volver")
        print("="*50)
        
        opcion = input("Seleccione un método: ")
        
        try:
            if opcion == '1':
                print("\n--- Parámetros para Bisección ---")
                a = float(input("Ingrese el límite inferior a: "))
                b = float(input("Ingrese el límite superior b: "))
                tol = float(input("Ingrese la tolerancia (ejemplo: 1e-6): "))
                max_iter = int(input("Ingrese el máximo de iteraciones: "))
                self.raiz = self.biseccion(a, b, tol, max_iter)
                self.metodo_raiz = "Bisección"
                
            elif opcion == '2':
                print("\n--- Parámetros para Newton-Raphson ---")
                x0 = float(input("Ingrese el valor inicial x0: "))
                tol = float(input("Ingrese la tolerancia (ejemplo: 1e-6): "))
                max_iter = int(input("Ingrese el máximo de iteraciones: "))
                self.raiz = self.newton_raphson(x0, tol, max_iter)
                self.metodo_raiz = "Newton-Raphson"
                
            elif opcion == '3':
                print("\n--- Parámetros para Secante ---")
                x0 = float(input("Ingrese el primer valor inicial x0: "))
                x1 = float(input("Ingrese el segundo valor inicial x1: "))
                tol = float(input("Ingrese la tolerancia (ejemplo: 1e-6): "))
                max_iter = int(input("Ingrese el máximo de iteraciones: "))
                self.raiz = self.secante(x0, x1, tol, max_iter)
                self.metodo_raiz = "Secante"
                
            elif opcion == '0':
                return
            else:
                print("✗ Opción no válida")
                
        except ValueError:
            print("✗ Error: Entrada no válida")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def menu_integracion(self):
        """Menú para seleccionar método de integración"""
        if self.raiz is None:
            print("\n⚠ Primero debe encontrar una raíz (opción 1)")
            return
        
        print("\n" + "="*50)
        print("MÉTODOS PARA CALCULAR EL ÁREA")
        print("="*50)
        print(f"Se integrará desde x = 0 hasta x = {self.raiz:.6f}")
        print("="*50)
        print("1. Regla del Rectángulo (Izquierda)")
        print("2. Regla del Trapecio")
        print("0. Volver")
        print("="*50)
        
        opcion = input("Seleccione un método: ")
        
        try:
            a = 0
            b = self.raiz
            
            if b < a:
                a, b = b, a
                print(f"\n⚠ Se invirtió el intervalo: [{a:.6f}, {b:.6f}]")
            
            n = int(input(f"Ingrese el número de subintervalos n: "))
            
            if opcion == '1':
                self.area = self.rectangulo_izquierda(a, b, n)
                self.metodo_integracion = 'rectangulo'
                self.graficar(a, b, n, 'rectangulo')
                
            elif opcion == '2':
                self.area = self.trapecio(a, b, n)
                self.metodo_integracion = 'trapecio'
                self.graficar(a, b, n, 'trapecio')
                
            elif opcion == '0':
                return
            else:
                print("✗ Opción no válida")
                
        except ValueError:
            print("✗ Error: Entrada no válida")
        except Exception as e:
            print(f"✗ Error: {e}")


def main():
    """Función principal"""
    print("\n")
    print("*" * 60)
    print("*" + " " * 58 + "*")
    print("*" + " " * 15 + "SIMULADOR NUMÉRICO" + " " * 25 + "*")
    print("*" + " " * 10 + "Cálculo de Raíces e Integración" + " " * 17 + "*")
    print("*" + " " * 58 + "*")
    print("*" * 60)
    
    simulador = SimuladorNumerico()
    simulador.menu_principal()


if __name__ == "__main__":
    main()
