# Simulador Numérico - Proyecto de Métodos Numéricos

## 📋 Descripción del Proyecto

Este programa implementa un simulador que combina dos técnicas fundamentales del análisis numérico:

1. **Búsqueda de raíces** mediante tres métodos diferentes
2. **Integración numérica** usando la raíz encontrada como límite de integración

## 🎯 Funcionalidades

### Métodos para Encontrar Raíces:
- **Bisección**: Método robusto que requiere un intervalo [a, b]
- **Newton-Raphson**: Método rápido que usa derivadas
- **Secante**: Método que no requiere calcular derivadas explícitamente

### Métodos de Integración:
- **Regla del Rectángulo (Izquierda)**: Aproximación usando rectángulos
- **Regla del Trapecio**: Aproximación usando trapecios

### Visualización:
- Gráfica de la función f(x)
- Punto que marca la raíz encontrada
- Área bajo la curva sombreada
- Información completa de resultados

## 🚀 Requisitos

```bash
pip install numpy matplotlib sympy
```

## 💻 Cómo Usar el Programa

### 1. Ejecutar el programa:
```bash
python simulador_numerico.py
```

### 2. Flujo de trabajo:

#### Paso 1: Ingresar una función
Cuando selecciones la opción 1, se te pedirá ingresar una función. Ejemplos:
- `x**3 - 4*x + 2`
- `sin(x) - x/2`
- `exp(x) - 3`
- `x**2 - 4`

#### Paso 2: Elegir método de raíz (Opción 1 del menú)
Selecciona uno de los tres métodos:

**Bisección:**
```
Intervalo [a, b]: -2, 2
Tolerancia: 1e-6
Máximo de iteraciones: 100
```

**Newton-Raphson:**
```
Valor inicial x0: 1
Tolerancia: 1e-6
Máximo de iteraciones: 100
```

**Secante:**
```
Valor inicial x0: 0
Valor inicial x1: 1
Tolerancia: 1e-6
Máximo de iteraciones: 100
```

#### Paso 3: Calcular área (Opción 2 del menú)
Una vez encontrada la raíz, selecciona un método de integración:
```
Número de subintervalos: 50
```

El programa calculará automáticamente el área desde x = 0 hasta x = raíz

### 3. Ver resultados:
- Se mostrará la raíz calculada
- Se mostrará el área aproximada
- Se generará una gráfica interactiva

## 📊 Ejemplo de Uso Completo

```
=== SIMULADOR NUMÉRICO ===
1. Elegir método para encontrar la raíz
2. Elegir método para integrar
0. Salir

> 1

Ingrese la función f(x): x**3 - 4*x + 2

MÉTODOS PARA ENCONTRAR RAÍCES
1. Bisección
2. Newton-Raphson
3. Secante

> 1

Ingrese el límite inferior a: -3
Ingrese el límite superior b: 0
Ingrese la tolerancia: 0.000001
Ingrese el máximo de iteraciones: 100

✓ Raíz encontrada: x = -2.21431974

> 2

MÉTODOS PARA CALCULAR EL ÁREA
Se integrará desde x = 0 hasta x = -2.21431974

1. Regla del Rectángulo (Izquierda)
2. Regla del Trapecio

> 2

Ingrese el número de subintervalos: 100

✓ Área aproximada: 3.52451876

[Se muestra la gráfica]
```

## 🎨 Características del Código

- **Orientado a Objetos**: Implementado con la clase `SimuladorNumerico`
- **Validación de entrada**: Manejo robusto de errores
- **Salida formateada**: Tablas con información de cada iteración
- **Visualización clara**: Gráficos informativos con matplotlib
- **Funciones simbólicas**: Uso de SymPy para derivadas automáticas

## 📈 Funciones Matemáticas Soportadas

El programa acepta las siguientes operaciones y funciones:
- Operadores: `+`, `-`, `*`, `/`, `**` (potencia)
- Funciones: `sin`, `cos`, `tan`, `exp`, `log`, `sqrt`
- Constantes: `pi`, `e`

## 🔍 Detalles de Implementación

### Método de Bisección:
- Garantiza convergencia si f(a) y f(b) tienen signos opuestos
- Velocidad de convergencia lineal
- Muy robusto pero más lento

### Método de Newton-Raphson:
- Convergencia cuadrática (muy rápido)
- Requiere buena aproximación inicial
- Puede fallar si la derivada es cero

### Método de la Secante:
- No requiere calcular derivadas explícitamente
- Convergencia superlineal
- Buena alternativa a Newton-Raphson

### Regla del Rectángulo:
- Aproximación simple usando rectángulos
- Error O(h²) donde h es el tamaño del paso

### Regla del Trapecio:
- Mejor aproximación que rectángulos
- Error O(h³) - más precisa

## 👥 Créditos

Proyecto desarrollado para la materia de Métodos Numéricos.

## 📝 Notas Adicionales

- El programa permite ingresar diferentes funciones sin reiniciar
- Todos los cálculos muestran el proceso iterativo completo
- Las gráficas son interactivas y se pueden guardar
- Los resultados se muestran con alta precisión (8 decimales)

## 🎓 Extensión: Interfaz Gráfica (Puntos Extra)

Para implementar una versión con interfaz gráfica usando tkinter o PyQt5, el código está diseñado de manera modular facilitando la integración con GUI.
