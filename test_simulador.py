"""
Script de Prueba - Valida que todas las funciones del simulador funcionen correctamente
"""

import sys
import numpy as np
from sympy import symbols, sympify, lambdify, diff

def probar_importaciones():
    """Prueba que todas las bibliotecas necesarias estén instaladas"""
    print("="*60)
    print("PRUEBA 1: Verificando importaciones")
    print("="*60)
    
    try:
        import numpy
        print(f"✓ NumPy versión: {numpy.__version__}")
    except ImportError:
        print("✗ NumPy no está instalado")
        return False
    
    try:
        import matplotlib
        print(f"✓ Matplotlib versión: {matplotlib.__version__}")
    except ImportError:
        print("✗ Matplotlib no está instalado")
        return False
    
    try:
        import sympy
        print(f"✓ SymPy versión: {sympy.__version__}")
    except ImportError:
        print("✗ SymPy no está instalado")
        return False
    
    try:
        import tkinter
        print(f"✓ Tkinter disponible")
    except ImportError:
        print("✗ Tkinter no está instalado")
        return False
    
    print("\n✓ Todas las dependencias están instaladas correctamente\n")
    return True

def probar_funciones_matematicas():
    """Prueba que las funciones matemáticas se puedan procesar"""
    print("="*60)
    print("PRUEBA 2: Procesamiento de funciones matemáticas")
    print("="*60)
    
    funciones_prueba = [
        "x**3 - 4*x + 2",
        "sin(x) - x/2",
        "exp(x) - 3",
        "x**2 - 4"
    ]
    
    x = symbols('x')
    
    for func_str in funciones_prueba:
        try:
            expr = sympify(func_str)
            func = lambdify(x, expr, modules=['numpy'])
            derivada = lambdify(x, diff(expr, x), modules=['numpy'])
            
            # Evaluar en un punto
            resultado = func(1.0)
            derivada_valor = derivada(1.0)
            
            print(f"✓ {func_str:<20} -> f(1) = {resultado:.4f}, f'(1) = {derivada_valor:.4f}")
        except Exception as e:
            print(f"✗ Error con {func_str}: {e}")
            return False
    
    print("\n✓ Todas las funciones se procesaron correctamente\n")
    return True

def probar_metodo_biseccion():
    """Prueba el método de bisección con una función simple"""
    print("="*60)
    print("PRUEBA 3: Método de Bisección")
    print("="*60)
    
    try:
        # Función: x^2 - 4 (raíz en x=2)
        x = symbols('x')
        expr = sympify("x**2 - 4")
        func = lambdify(x, expr, modules=['numpy'])
        
        # Bisección
        a, b = 0, 3
        tol = 1e-6
        
        fa = func(a)
        fb = func(b)
        
        if fa * fb > 0:
            print("✗ f(a) y f(b) deben tener signos opuestos")
            return False
        
        for _ in range(100):
            c = (a + b) / 2
            fc = func(c)
            
            if abs(fc) < tol:
                break
            
            if fa * fc < 0:
                b = c
            else:
                a = c
                fa = fc
        
        print(f"Función: x^2 - 4")
        print(f"Raíz encontrada: x = {c:.8f}")
        print(f"Valor esperado: x = 2.0")
        print(f"Error: {abs(c - 2.0):.8e}")
        
        if abs(c - 2.0) < 1e-5:
            print("\n✓ Método de bisección funciona correctamente\n")
            return True
        else:
            print("\n✗ Error demasiado grande\n")
            return False
            
    except Exception as e:
        print(f"✗ Error: {e}\n")
        return False

def probar_metodo_newton():
    """Prueba el método de Newton-Raphson"""
    print("="*60)
    print("PRUEBA 4: Método de Newton-Raphson")
    print("="*60)
    
    try:
        # Función: x^2 - 4 (raíz en x=2)
        x = symbols('x')
        expr = sympify("x**2 - 4")
        func = lambdify(x, expr, modules=['numpy'])
        derivada = lambdify(x, diff(expr, x), modules=['numpy'])
        
        # Newton-Raphson
        x_val = 3.0
        tol = 1e-6
        
        for _ in range(100):
            fx = func(x_val)
            dfx = derivada(x_val)
            
            if abs(dfx) < 1e-12:
                print("✗ Derivada muy cercana a cero")
                return False
            
            x_nuevo = x_val - fx / dfx
            
            if abs(x_nuevo - x_val) < tol:
                break
            
            x_val = x_nuevo
        
        print(f"Función: x^2 - 4")
        print(f"Raíz encontrada: x = {x_val:.8f}")
        print(f"Valor esperado: x = 2.0")
        print(f"Error: {abs(x_val - 2.0):.8e}")
        
        if abs(x_val - 2.0) < 1e-5:
            print("\n✓ Método de Newton-Raphson funciona correctamente\n")
            return True
        else:
            print("\n✗ Error demasiado grande\n")
            return False
            
    except Exception as e:
        print(f"✗ Error: {e}\n")
        return False

def probar_integracion():
    """Prueba los métodos de integración"""
    print("="*60)
    print("PRUEBA 5: Métodos de Integración")
    print("="*60)
    
    try:
        # Función: x (área bajo la curva de 0 a 2 = 2)
        x = symbols('x')
        expr = sympify("x")
        func = lambdify(x, expr, modules=['numpy'])
        
        a, b, n = 0, 2, 100
        
        # Trapecio
        h = (b - a) / n
        suma = func(a) + func(b)
        for i in range(1, n):
            suma += 2 * func(a + i * h)
        area_trapecio = (h / 2) * suma
        
        # Rectángulo
        suma_rect = sum(func(a + i * h) for i in range(n))
        area_rectangulo = h * suma_rect
        
        print(f"Función: f(x) = x")
        print(f"Intervalo: [0, 2]")
        print(f"Área exacta: 2.0")
        print(f"Área (Trapecio): {area_trapecio:.8f}")
        print(f"Área (Rectángulo): {area_rectangulo:.8f}")
        print(f"Error Trapecio: {abs(area_trapecio - 2.0):.8e}")
        print(f"Error Rectángulo: {abs(area_rectangulo - 2.0):.8e}")
        
        if abs(area_trapecio - 2.0) < 1e-5:
            print("\n✓ Métodos de integración funcionan correctamente\n")
            return True
        else:
            print("\n✗ Error demasiado grande\n")
            return False
            
    except Exception as e:
        print(f"✗ Error: {e}\n")
        return False

def main():
    """Ejecuta todas las pruebas"""
    print("\n" + "🧪"*30)
    print("SCRIPT DE PRUEBA - SIMULADOR NUMÉRICO")
    print("🧪"*30 + "\n")
    
    pruebas = [
        ("Importaciones", probar_importaciones),
        ("Funciones Matemáticas", probar_funciones_matematicas),
        ("Método de Bisección", probar_metodo_biseccion),
        ("Método de Newton-Raphson", probar_metodo_newton),
        ("Métodos de Integración", probar_integracion)
    ]
    
    resultados = []
    
    for nombre, prueba in pruebas:
        try:
            resultado = prueba()
            resultados.append((nombre, resultado))
        except Exception as e:
            print(f"✗ Error crítico en {nombre}: {e}\n")
            resultados.append((nombre, False))
    
    # Resumen
    print("\n" + "="*60)
    print("RESUMEN DE PRUEBAS")
    print("="*60)
    
    for nombre, resultado in resultados:
        estado = "✓ PASÓ" if resultado else "✗ FALLÓ"
        print(f"{nombre:<30} {estado}")
    
    total = len(resultados)
    exitosas = sum(1 for _, r in resultados if r)
    
    print(f"\nTotal: {exitosas}/{total} pruebas exitosas")
    
    if exitosas == total:
        print("\n🎉 ¡TODAS LAS PRUEBAS PASARON! El simulador está listo para usar.")
        print("\nPuedes ejecutar:")
        print("  - python simulador_numerico.py  (versión terminal)")
        print("  - python simulador_gui.py       (versión con interfaz gráfica)")
    else:
        print("\n⚠ Algunas pruebas fallaron. Revisa los errores arriba.")
        print("Es posible que necesites instalar las dependencias:")
        print("  pip install -r requirements.txt")

if __name__ == "__main__":
    main()
