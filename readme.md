# 🕹️ Control Panel Web - Protocolos HTTP (GET & POST)

Este proyecto consiste en un panel de control centralizado desarrollado con **Python** y el micro-framework **Flask**. El objetivo principal es demostrar de forma práctica la diferencia y el uso de los métodos de petición **HTTP GET** y **POST** en un entorno web moderno.

## 🚀 Características del Proyecto

* **Interfaz Minimalista:** Diseño "Dark Mode" centrado y responsivo utilizando **Bootstrap 5**.
* **Gestión de Peticiones:**
    * **GET:** Carga la interfaz y recupera el estado actual del panel.
    * **POST:** Envía comandos de control (luces, servidor, firewall) de forma segura en el cuerpo de la petición.
* **Log de Actividad en Tiempo Real:** Visualización dinámica de las acciones ejecutadas mediante el motor de plantillas **Jinja2**.
* **Arquitectura Limpia:** Separación total de lógica (Backend) y presentación (Templates).

## 🛠️ Tecnologías Utilizadas

* **Backend:** Python 3.x + Flask.
* **Frontend:** HTML5, CSS3 (Flexbox/Grid), Bootstrap 5.
* **Iconografía:** FontAwesome 6.
* **Servidor:** Werkzeug (Servidor de desarrollo local).

## 📂 Estructura de Archivos

```text
Panel_get_y_post/
├── app.py              # Lógica del servidor y manejo de rutas
├── templates/          # Directorio de vistas HTML
│   └── index.html      # Interfaz de usuario (Dashboard)
└── README.md           # Documentación del proyecto
🔧 Instalación y Ejecución
Instalar dependencias:
Asegúrate de tener Flask instalado en tu entorno:

Bash
python -m pip install flask
Iniciar el servidor:
Ejecuta el script principal:

Bash
python app.py
Acceder al Panel:
Abre tu navegador y entra en: http://127.0.0.1:5000

🧠 Explicación Técnica (Defensa del Proyecto)
¿Por qué POST para las acciones? Se utiliza el método POST para las acciones del panel porque estas modifican el estado del sistema (emulado). Esto evita que las acciones se guarden en el historial del navegador o se reenvíen accidentalmente al refrescar la página.

Manejo de Memoria: Los logs se almacenan en una lista de Python que el servidor inyecta dinámicamente en el HTML cada vez que se recibe una nueva interacción.

Desarrollado por: Diego

Asignatura: Entornos de desarrollo - 1º DAM