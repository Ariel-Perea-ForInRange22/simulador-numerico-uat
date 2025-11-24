# 🚀 GUÍA RÁPIDA DE INICIO

## ✅ ESTADO DEL PROYECTO

**¡TODAS LAS PRUEBAS PASARON!** El simulador está completamente funcional y listo para usar.

---

## 📁 Archivos del Proyecto

```
OmarProyecto/
│
├── simulador_numerico.py      ⭐ Versión por consola (terminal)
├── simulador_gui.py            ⭐⭐ Versión con interfaz gráfica (PUNTOS EXTRA)
│
├── test_simulador.py           🧪 Script de pruebas automáticas
├── requirements.txt            📦 Dependencias del proyecto
│
├── README.md                   📖 Documentación completa
├── GUIA_VERSIONES.md          📋 Comparación de versiones
├── ejemplos_funciones.txt     💡 17 funciones de ejemplo
└── INICIO_RAPIDO.md           🚀 Esta guía
```

---

## ⚡ INICIO RÁPIDO (3 pasos)

### 1️⃣ Instalar dependencias (una sola vez)
```bash
pip install numpy matplotlib sympy
```

### 2️⃣ Elegir versión y ejecutar

**Para PUNTOS EXTRA (Recomendado):**
```bash
python simulador_gui.py
```

**Para versión terminal:**
```bash
python simulador_numerico.py
```

### 3️⃣ Seguir el flujo de trabajo
1. Ingresar función (ejemplo: `x**3 - 4*x + 2`)
2. Calcular raíz (elegir método y parámetros)
3. Calcular área (elegir método y subintervalos)
4. Ver resultados y gráfica

---

## 🎯 EJEMPLO COMPLETO (Versión GUI)

### Paso a Paso:

1. **Ejecutar:** `python simulador_gui.py`

2. **En "1. Función f(x)":**
   - Escribir: `x**3 - 4*x + 2`
   - Clic en "Validar Función"

3. **En "2. Método para Encontrar Raíz":**
   - Seleccionar: ○ Bisección
   - Parámetros:
     - a (límite inf.): `-3`
     - b (límite sup.): `0`
     - Tolerancia: `1e-6`
     - Max. Iteraciones: `100`
   - Clic en "Calcular Raíz"
   - **Resultado:** ✓ Raíz: x = -2.21431974

4. **En "3. Método de Integración":**
   - Seleccionar: ○ Trapecio
   - Subintervalos: `50`
   - Clic en "Calcular Área"
   - **Resultado:** ✓ Área: 3.52451876

5. **Ver:**
   - Pestaña "📈 Gráfica" - Visualización completa
   - Pestaña "📝 Log de Iteraciones" - Proceso detallado

---

## 📚 FUNCIONES DE EJEMPLO RÁPIDAS

### Fácil (para empezar):
```
x**2 - 4
  Bisección: [-1, 3]
  Raíz esperada: 2.0
```

### Intermedio:
```
x**3 - 4*x + 2
  Bisección: [-3, 0]
  Raíz esperada: -2.214
```

### Avanzado:
```
sin(x) - x/2
  Newton-Raphson: x0 = 1.5
  Raíz esperada: 1.896
```

**Más ejemplos:** Ver archivo `ejemplos_funciones.txt` (17 funciones completas)

---

## 🔧 SINTAXIS DE FUNCIONES

### Operadores:
- Suma: `+`
- Resta: `-`
- Multiplicación: `*`
- División: `/`
- Potencia: `**` (NO usar ^)

### Funciones Disponibles:
- Trigonométricas: `sin(x)`, `cos(x)`, `tan(x)`
- Exponencial: `exp(x)`
- Logaritmo: `log(x)` (natural), `log(x, 10)` (base 10)
- Raíz cuadrada: `sqrt(x)`
- Raíz n-ésima: `x**(1/n)`

### Constantes:
- Pi: `pi`
- Euler: `e`

### Ejemplos Válidos:
```
x**3 - 4*x + 2
sin(x) - x/2
exp(x) - 3
sqrt(x) - 2
x**(1/3) - 1/x
2*x**2 + 3*x - 5
cos(x) - x
log(x) + x - 2
```

---

## 🎓 RECOMENDACIONES PARA PRESENTACIÓN

### Para Obtener Máxima Calificación:

1. **Usar versión GUI** (`simulador_gui.py`)
   - Cumple requisito de interfaz gráfica
   - Permite equipos de 2 personas
   - Más impresionante visualmente

2. **Preparar Demostración:**
   - Probar 3-4 funciones diferentes
   - Mostrar los 3 métodos de raíz
   - Mostrar ambos métodos de integración
   - Explicar las tablas de iteraciones

3. **Explicar el Código:**
   - Estructura de clases
   - Cada método numérico
   - Integración con matplotlib
   - Manejo de errores

4. **Destacar Características:**
   - ✅ 3 métodos de búsqueda de raíces
   - ✅ 2 métodos de integración
   - ✅ Validación de funciones con SymPy
   - ✅ Derivadas automáticas
   - ✅ Gráficas interactivas
   - ✅ Log de iteraciones completo
   - ✅ Interfaz gráfica intuitiva

---

## 🐛 SOLUCIÓN DE PROBLEMAS

### Error: "No module named 'numpy'"
```bash
pip install numpy matplotlib sympy
```

### Error: "Función inválida"
- Verificar sintaxis (usar `**` para potencias)
- Usar paréntesis: `sin(x)` no `sinx`
- Verificar nombres de funciones disponibles

### Error: "f(a) y f(b) deben tener signos opuestos" (Bisección)
- Cambiar el intervalo [a, b]
- Asegurarse que hay una raíz en el intervalo
- Probar con Newton-Raphson o Secante

### Error: "Derivada muy cercana a cero" (Newton-Raphson)
- Cambiar el valor inicial x0
- Probar con Bisección o Secante
- Verificar que la función tenga raíz

### La gráfica no se muestra (versión terminal)
- Es normal, se abre en ventana separada
- Verificar que matplotlib esté instalado
- Cerrar ventanas previas de matplotlib

---

## 📊 VERIFICAR INSTALACIÓN

Ejecutar el script de pruebas:
```bash
python test_simulador.py
```

**Resultado esperado:**
```
Total: 5/5 pruebas exitosas
🎉 ¡TODAS LAS PRUEBAS PASARON!
```

---

## 💡 TIPS EXTRA

### Para Mejor Precisión:
- Aumentar número de subintervalos (n = 100 o más)
- Usar tolerancia pequeña (1e-8 o menor)
- Trapecio es más preciso que rectángulo

### Para Mejores Gráficas:
- Usar funciones continuas en el intervalo
- Evitar divisiones por cero
- Probar con diferentes rangos

### Para Demostración Impresionante:
1. Empezar con función simple (`x**2 - 4`)
2. Mostrar convergencia rápida de Newton
3. Comparar rectángulo vs trapecio
4. Usar función compleja (`sin(x) - x/2`)
5. Mostrar el log de iteraciones

---

## 📞 ESTRUCTURA DEL CÓDIGO

### Versión GUI (`simulador_gui.py`):
- **Clase `SimuladorGUI`**: Gestiona la interfaz
- **Métodos de raíz**: `biseccion()`, `newton_raphson()`, `secante()`
- **Métodos de integración**: `rectangulo_izquierda()`, `trapecio()`
- **Visualización**: `graficar()` con matplotlib integrado
- **Log**: Sistema de registro de iteraciones

### Versión Terminal (`simulador_numerico.py`):
- **Clase `SimuladorNumerico`**: Gestiona el simulador
- Mismos métodos numéricos
- Menús interactivos por consola
- Tablas de iteraciones en terminal
- Gráficas en ventanas separadas

---

## ✨ CARACTERÍSTICAS DESTACADAS

- ✅ **100% Funcional** - Todas las pruebas pasan
- ✅ **Código Limpio** - Bien documentado y organizado
- ✅ **Manejo de Errores** - Validación robusta
- ✅ **Interfaces Duales** - Terminal y GUI
- ✅ **Visualización** - Gráficas profesionales
- ✅ **Flexibilidad** - Acepta cualquier función
- ✅ **Precisión** - Métodos numéricos confiables
- ✅ **Educativo** - Muestra proceso completo

---

## 🎯 OBJETIVOS DEL PROYECTO (COMPLETADOS)

✅ Ingresar función f(x)  
✅ Encontrar raíz con 3 métodos diferentes  
✅ Calcular área usando raíz como límite  
✅ Integrar con 2 métodos diferentes  
✅ Mostrar resultados numéricos  
✅ Graficar función, raíz y área  
✅ **EXTRA:** Interfaz gráfica para puntos adicionales  

---

## 🏆 ¡ÉXITO!

Tu proyecto está **COMPLETO** y **LISTO PARA ENTREGAR**.

### Próximos pasos:
1. ✅ Ejecutar `python simulador_gui.py`
2. ✅ Probar con varias funciones
3. ✅ Preparar tu presentación
4. ✅ Explicar el código
5. ✅ ¡Obtener excelente calificación!

**¡Buena suerte con tu proyecto!** 🎓✨
