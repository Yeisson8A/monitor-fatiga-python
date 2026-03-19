# **Monitor de Bienestar y Fatiga Ocular**

Proyecto desarrollado en Python como una herramienta de visión artificial diseñada para prevenir la fatiga ocular digital. Utiliza biometría facial en tiempo real para monitorear la frecuencia de parpadeo (BPM), detectar niveles de estrés mediante geometría facial y alertar al usuario cuando es necesario tomar un descanso.

## **Stack Tecnológico**

- **Lenguaje:** Python 3.10 (Optimizado para estabilidad de ML).
- **Visión Artificial:** `Dlib` & `Face Recognition` (HOG Algorithm).
- **Procesamiento de Datos:** `NumPy`, `SciPy` & `Collections`.
- **Alertas de Sistema:** `Plyer` (Notificaciones nativas) & `Screen-brightness-control`.
- **Persistencia:** Logging en CSV y Reportes Ejecutivos en TXT.

## **Características Principales**

- **Cálculo de EAR (Eye Aspect Ratio):** Monitoreo preciso del cierre de párpados para contabilizar parpadeos reales.
- **Detección de Tensión:** Análisis de la distancia entre cejas y ojos para identificar periodos de alta concentración o estrés.
- **Sistema de Alertas Dinámicas:**
    - **Regla 20-20-20:** Recordatorios automáticos para descansar la vista.
    - **Bajo BPM:** Alerta si la frecuencia de parpadeo cae por debajo de los niveles saludables.
    - **Protección Activa:** Reducción automática del brillo de pantalla ante fatiga detectada.
- **Arquitectura Data-Driven:** Registro detallado de cada evento en una carpeta `/data` para análisis posterior.

## **Estructura del Proyecto**

````
monitor-fatiga-python/
├── constants/                # Constantes de la aplicación
├── core/
│   ├── alerts_manager.py     # Lógica de notificaciones y control de hardware
│   └── vision_engine.py      # Motor de procesamiento dlib y cálculo de EAR
├── enums/                    
│   ├── estado_humano_enum.py # Enumeración con los diferentes estados
│   └── evento_enum.py        # Enumeración con los diferentes eventos
├── utils/                    # Funciones utilitarias para almacenamiento del log
├── main.py                   # Orquestador principal de la aplicación
└── requirements.txt          # Dependencias del proyecto
````

## **Requisitos**
- Python 3.10

### **Crear entorno virtual**
`py -3.10 -m venv venv`

### **Activar entorno virtual**
`venv\Scripts\activate`

### **Instalación librería Dlib**

- Instalar **Visual Studio 2022** con la opción `Desktop Development with C++` o bien **Visual Studio Build Tools para C++**: https://visualstudio.microsoft.com/es/visual-cpp-build-tools/
- Deben estar seleccionados los componentes: **MSVC v14x**, **Windows 11 SDK** y **CMake**.
- Dentro del proyecto ejecutar los siguientes comandos:
    - `git clone https://github.com/davisking/dlib.git`
    - `cd dlib`
    - `pip install build`
    - `python -m build --wheel`: Esto creará dentro de la carpeta dlib una nueva carpeta **dist** con la compilación de la librería 
    - `pip install dist/dlib-<version>.whl`: Se procede a instalar la librería, para lo que dentro de la carpeta **dlib/dist** se deberá tener un archivo con extensión **whl**, **por ejemplo: dlib-20.0.99-cp310-cp310-win_amd64.whl**

### **Instalar dependencias**
`pip install -r requirements.txt`

## **Ejecutar aplicación**
`python -m app.main`