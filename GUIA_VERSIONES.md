# Guía de Versiones del Simulador Numérico

## 📦 Archivos del Proyecto

El proyecto incluye DOS versiones completas del simulador:

### 1. Versión por Consola (Terminal)
**Archivo:** `simulador_numerico.py`

**Características:**
- ✅ Interfaz de línea de comandos (CLI)
- ✅ Menú textual interactivo
- ✅ Fácil de ejecutar en cualquier sistema
- ✅ Tablas de iteraciones detalladas en consola
- ✅ Gráficas en ventanas separadas con matplotlib

**Ventajas:**
- Ligero y rápido
- No requiere bibliotecas gráficas adicionales
- Ideal para servidores o sistemas sin GUI
- Perfecto para debugging y análisis detallado

**Cómo ejecutar:**
```bash
python simulador_numerico.py
```

---

### 2. Versión con Interfaz Gráfica (GUI)
**Archivo:** `simulador_gui.py`

**Características:**
- ✅ Interfaz gráfica moderna con tkinter
- ✅ Todos los controles en una sola ventana
- ✅ Gráfica integrada en tiempo real
- ✅ Log de iteraciones con scroll
- ✅ Validación visual de entrada
- ✅ Botones y controles intuitivos

**Ventajas:**
- Muy amigable para usuarios no técnicos
- Visualización inmediata de resultados
- Todos los datos en una pantalla
- Profesional y presentable
- **¡PUNTOS EXTRA del proyecto!** 🎯

**Cómo ejecutar:**
```bash
python simulador_gui.py
```

---

## 🎯 Recomendación para el Proyecto

### Para PUNTOS EXTRA:
**Usa la versión GUI:** `simulador_gui.py`
- Es más impresionante visualmente
- Demuestra conocimiento de interfaces gráficas
- Cumple con el requisito de "interfaz gráfica para puntos extra"
- Permite trabajo en equipos de 2 personas

### Para Practicar:
**Usa la versión CLI:** `simulador_numerico.py`
- Mejor para entender el proceso paso a paso
- Tablas de iteraciones más claras
- Más fácil de debuguear

---

## 📊 Comparación Detallada

| Característica | CLI (Terminal) | GUI (Gráfica) |
|---------------|----------------|---------------|
| **Facilidad de uso** | Media | Alta |
| **Presentación** | Texto | Visual |
| **Puntos extra** | ❌ No | ✅ Sí |
| **Portabilidad** | Alta | Media |
| **Iteraciones visibles** | Tabla en consola | Log con scroll |
| **Gráficas** | Ventana separada | Integrada |
| **Validación** | Al ejecutar | En tiempo real |
| **Profesionalismo** | Funcional | Alto |
| **Equipos de 2** | ❌ No | ✅ Sí |

---

## 🚀 Instalación de Dependencias

Ambas versiones requieren las mismas bibliotecas:

```bash
pip install -r requirements.txt
```

O manualmente:
```bash
pip install numpy matplotlib sympy
```

**Nota:** tkinter viene incluido con Python (no necesita instalación adicional)

---

## 🎨 Capturas de Pantalla Conceptuales

### Versión CLI (Terminal):
```
=== SIMULADOR NUMÉRICO ===
1. Elegir método para encontrar la raíz
2. Elegir método para integrar
0. Salir

> 1

INGRESO DE FUNCIÓN
f(x) = x**3 - 4*x + 2

MÉTODOS PARA ENCONTRAR RAÍCES
1. Bisección
2. Newton-Raphson
3. Secante

> 1

--- Método de Bisección ---
Iter  a           b           c           f(c)        Error
------------------------------------------------------------------
0     -3.000000   0.000000    -1.500000   -4.875e+00  3.000000
1     -3.000000   -1.500000   -2.250000   -1.641e+00  1.500000
...

✓ Raíz encontrada: x = -2.21431974
```

### Versión GUI (Gráfica):
```
┌─────────────────────────────────────────────────────────┐
│  🔢 SIMULADOR NUMÉRICO - Interfaz Gráfica              │
├──────────────────┬──────────────────────────────────────┤
│ 1. Función f(x)  │                                      │
│ f(x) = [______]  │        [Gráfica interactiva]        │
│ [Validar]        │                                      │
│                  │     Función, raíz y área             │
│ 2. Método Raíz   │        visualizadas                 │
│ ○ Bisección      │                                      │
│ ○ Newton-Raphson │                                      │
│ ○ Secante        │                                      │
│ [Calcular Raíz]  │                                      │
│                  │                                      │
│ 3. Integración   │    ────────────────────────         │
│ ○ Rectángulo     │    Log de iteraciones               │
│ ○ Trapecio       │    con scroll                       │
│ [Calcular Área]  │                                      │
└──────────────────┴──────────────────────────────────────┘
```

---

## 🏆 Ventajas de Entregar la Versión GUI

1. **Impacto Visual:** Los profesores aprecian interfaces bien diseñadas
2. **Puntos Extra:** Cumple con el requisito explícito del proyecto
3. **Demostración:** Muestra dominio de múltiples tecnologías
4. **Usabilidad:** Cualquiera puede usarlo sin conocimientos técnicos
5. **Trabajo en Equipo:** Permite equipos de hasta 2 personas

---

## 📝 Sugerencias de Presentación

### Si presentas la versión GUI:
- Menciona que incluye **todas las funcionalidades requeridas**
- Destaca la **integración visual** de gráfica y resultados
- Explica que es **fácil de usar** para cualquier usuario
- Resalta el **log de iteraciones** que muestra el proceso completo

### Si presentas la versión CLI:
- Enfatiza la **claridad de las tablas** de iteraciones
- Menciona la **portabilidad** y ligereza del código
- Destaca el **control total** sobre el proceso
- Muestra las **gráficas detalladas** de matplotlib

---

## 🔧 Personalización

Ambas versiones están diseñadas para ser fácilmente modificables:

### Agregar nuevos métodos:
1. Implementa el método en la clase correspondiente
2. Agrega la opción en el menú (CLI) o radio button (GUI)
3. Conecta con la función de cálculo

### Cambiar estilos (GUI):
- Colores: Modifica los parámetros `bg`, `fg` en los widgets
- Fuentes: Cambia los valores de `font=('Arial', 10)`
- Layout: Ajusta los parámetros `grid()` y `pack()`

### Agregar validaciones:
- Ambas versiones usan try-except para manejar errores
- Agrega tus propias validaciones en los métodos correspondientes

---

## 📚 Archivos Adicionales del Proyecto

- `README.md` - Documentación completa del proyecto
- `ejemplos_funciones.txt` - 17 funciones de prueba con parámetros
- `requirements.txt` - Dependencias del proyecto
- Este archivo - Comparación de versiones

---

## ✨ Conclusión

**Para maximizar tu calificación:**
1. ✅ Usa `simulador_gui.py` (versión con interfaz gráfica)
2. ✅ Trabaja en equipo (máximo 2 personas)
3. ✅ Prueba con varias funciones de `ejemplos_funciones.txt`
4. ✅ Prepara una demostración en vivo
5. ✅ Explica el código y los métodos implementados

**¡Buena suerte con tu proyecto!** 🎓
