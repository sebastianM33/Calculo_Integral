# 🧮 Math Suite (Tu Ayudante Matemático)

¡Bienvenido a Math Suite! Una aplicación amigable diseñada para ayudarte a resolver y entender tus problemas de matemáticas paso a paso. No solo te da el resultado final, sino que te explica el procedimiento como un profesor y te muestra gráficas visuales para que entiendas de dónde sale cada número.

## ✨ ¿Para qué sirve y cómo te ayuda?

Math Suite está pensada para ser tu compañero de estudio. Sirve para comprobar tus tareas, estudiar para tus exámenes y visualizar problemas difíciles de forma sencilla. Incluye todas estas herramientas:

### 1. 📐 Geometría y Trigonometría
- **Figuras Básicas:** Calcula fácilmente el área y el perímetro de cuadrados, círculos, triángulos y polígonos, dibujando la figura con tus medidas reales.
- **Triángulos Rectángulos:** Si solo conoces dos datos de un triángulo (por ejemplo, un lado y un ángulo), la aplicación descubrirá todas las demás medidas por ti y dibujará el triángulo a escala.

### 2. 📈 Álgebra y Ecuaciones
- **Sistemas de Ecuaciones (2x2 y 3x3):** Resuelve problemas con 2 o 3 incógnitas o letras. Te muestra todo el procedimiento usando los métodos clásicos de la escuela (Regla de Cramer, Sustitución, Igualación o Reducción) y grafica las líneas para que veas exactamente dónde se cruzan.
- **Pendientes de una Recta:** Ingresa dos puntos de un plano y descubre qué tan inclinada está la línea que los une, viendo la recta en una gráfica.

### 3. ∫ Cálculo e Integrales
- **Integrales Básicas (Área bajo la curva):** Resuelve la integral y te muestra la zona sombreada en la gráfica.
- **Integrales Avanzadas:** Si tienes ejercicios difíciles, la aplicación te muestra el paso a paso para resolver integrales por **Partes** o por **Fracciones Parciales**, graficando tus resultados para que puedas compararlos.

---

## 🛠️ Tecnologías y Dependencias

Para lograr la mejor experiencia interactiva (gráficas, interfaz moderna y cálculo simbólico analítico), el proyecto utiliza las siguientes librerías de vanguardia:

- **[Flet](https://flet.dev/)**: Motor de la interfaz gráfica de usuario (GUI).
- **[SymPy](https://www.sympy.org/)**: Sistema de álgebra computacional para resolución de integrales, derivadas y formateo LaTeX.
- **[Matplotlib](https://matplotlib.org/)**: Motor de renderizado para los planos cartesianos y generación del texto matemático en imágenes transparentes.
- **[NumPy](https://numpy.org/)**: Procesamiento numérico y generación de vectores continuos.

---

## 🚀 Instalación y Uso

### 1. Requisitos Previos

Asegúrate de tener Python 3.9 o superior instalado en tu sistema. Luego, descarga e instala las dependencias necesarias ejecutando en tu terminal:

```bash
pip install flet sympy matplotlib numpy
```

### 2. Iniciar la Interfaz Gráfica (Recomendado) 💻

Para arrancar la interfaz visual moderna, simplemente ejecuta el script principal de UI:

```bash
python interfazFlet.py
```
> **📱 Diseño Responsivo:** La interfaz visual fue construida bajo el patrón *Mobile-First*. Si la ventana se achica o se ejecuta desde un teléfono móvil, todos los paneles, botones y gráficas se ajustarán elásticamente a la resolución de tu pantalla para que nunca pierdas el control.

### 3. Interfaz de Terminal (CLI) 🖳

Si te encuentras en un entorno de servidor o prefieres la experiencia clásica en la consola paso a paso, también cuentas con un robusto menú interactivo de terminal:

```bash
python interfaz.py
```

---
*¡Disfruta aprendiendo, validando y resolviendo matemáticas!* 🚀
