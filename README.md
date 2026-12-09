# Droid Tor ZLibrary

Aplicación Android para acceder a contenido público a través de la red Tor y APIs legítimas.

## 📂 Ubicación del Proyecto

```
/root/dndroid-tor-zlibrary/
```

## 🏗️ Estructura del Proyecto

```
dndroid-tor-zlibrary/
├── main.py              # Lógica principal (Tor, ZLibrary, FreeLLM AI)
├── app.py               # Aplicación Kivy con interfaz gráfica
├── gui.kv               # Definición de interfaz Kivy
├── buildozer.spec       # Configuración para compilar APK Android
├── requirements.txt     # Dependencias Python
├── README.md            # Esta documentación
├── graphics/            # Recursos gráficos (iconos, imágenes)
│   ├── icon.png
│   └── splash.png
└── bin/                 # APK compilada (después de buildozer)
```

## 🚀 Características

- **Conexión Tor**: Navegación anónima y segura
- **Búsqueda de contenido**: Integración con ZLibrary y repositorios públicos
- **Asistente IA**: Integración con FreeLLM y otros servicios autorizados
- **Interfaz profesional**: Diseño responsivo con Kivy/KivyMD
- **Privacidad**: Cumple con buenas prácticas de seguridad

## 📋 Requisitos

### Sistema
- Python 3.8+
- Tor (opcional, para conexión anónima)
- Android SDK (para compilar APK)

### Dependencias Python
```bash
pip install -r requirements.txt
```

## 🛠️ Instalación

### 1. Clonar/Descargar el proyecto
```bash
cd /root/dndroid-tor-zlibrary
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3. Ejecutar en escritorio (pruebas)
```bash
python app.py
```

### 4. Compilar para Android
```bash
buildozer android debug
```

La APK se generará en `bin/`.

## ⚙️ Configuración

### API de IA
1. Obtener una clave API válida de FreeLLM u otro servicio autorizado
2. Configurar en la app: Ajustes → API Key IA

### Conexión Tor
1. Instalar Tor en el dispositivo
2. La app se conectará automáticamente al proxy SOCKS5

## 📱 Uso

1. **Iniciar la app**
2. **Conectar Tor** (opcional): Presionar el botón 🧅
3. **Buscar contenido**: Escribir en la barra de búsqueda
4. **Descargar**: Seleccionar el item deseado

## 🔒 Seguridad y Privacidad

- Todo el tráfico puede enrutarse por Tor
- No se almacenan datos personales
- Claves API encriptadas localmente
- Código abierto y auditable

## 📄 Licencia

MIT License - Código abierto para uso personal y educativo.

## 🔗 Enlaces

- **Repositorio**: [GitHub](https://github.com/Xhumano123/dndroid-tor-zlibrary)
- **Documentación**: Ver este README

## ⚠️ Aviso Legal

Esta aplicación está diseñada para acceder a **contenido público y legítimo**. 
El usuario es responsable de cumplir con las leyes de su jurisdicción y los 
términos de servicio de las APIs utilizadas.

---

Desarrollado con ❤️ usando Python, Kivy y tecnologías abiertas.
