# ❄️ ColdGuard AI — Guía Completa de Implementación, GitHub y Despliegue

Esta guía contiene la estructura exacta del proyecto, los archivos de configuración iniciales y los comandos paso a paso para ejecutar el prototipo en Docker, activar el pipeline CI/CD en GitHub y capturar todas las evidencias requeridas por la rúbrica de la UTP.

---

## 📁 1. Estructura de Carpetas del Proyecto

Crea una carpeta raíz llamada `coldguard-ai` en tu computadora y organiza los archivos exactamente como se muestra a continuación:

```text
coldguard-ai/
├── .github/
│   └── workflows/
│       └── ci-cd.yml          # Pipeline automatizado de pruebas y build Docker
├── mosquitto/
│   └── config/
│       └── mosquitto.conf     # Configuración del broker MQTT
├── iot_simulator/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── sensor_node.py         # Simulador de sensores IoT (temperatura/humedad)
├── backend_ai/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── prompts.py             # Ingeniería de Prompts y conexión con OpenAI
│   └── worker.py              # Procesador MQTT, SQLite y disparador de alertas IA
├── frontend/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py                 # Dashboard interactivo en Streamlit
├── tests/
│   └── test_ai_logic.py       # Pruebas unitarias ejecutadas por GitHub Actions
├── .env                       # Variables de entorno (NO subir a GitHub)
├── .gitignore                 # Archivos excluidos del repositorio
├── docker-compose.yml         # Orquestador de los 4 microservicios
└── README.md                  # Documentación técnica del repositorio
```

---

## ⚙️ 2. Archivos Base del Repositorio

### 2.1. `.gitignore`
Crea este archivo en la raíz para evitar que tu API Key de OpenAI o archivos temporales se suban a GitHub:
```gitignore
.env
__pycache__/
*.py[cod]
*.db
.pytest_cache/
```

### 2.2. `.env`
Crea este archivo en la raíz con tu clave de OpenAI (si aún no tienes una, el sistema usará automáticamente un modo de respaldo inteligente para no interrumpir tu demostración):
```env
OPENAI_API_KEY=sk-tu-api-key-aqui
```

### 2.3. `README.md`
Documentación principal que se mostrará en la portada de tu repositorio en GitHub:
```markdown
# ❄️ ColdGuard AI: Monitoreo IoT y Diagnóstico Predictivo para Cadenas de Frío

Proyecto Final — Curso de Integración de Tecnologías Emergentes (UTP).

## 🚀 Descripción
Sistema automatizado basado en microservicios que supervisa en tiempo real la temperatura ($2^\circ\text{C} - 8^\circ\text{C}$) y humedad de cámaras frigoríficas farmacéuticas. Ante excursiones térmicas, un motor de **IA Generativa** diagnostica la causa probable y emite protocolos de contingencia inmediatos.

## 🛠️ Arquitectura y Tecnologías
* **IoT & Mensajería:** Python (`paho-mqtt`) + Eclipse Mosquitto MQTT.
* **IA Generativa:** OpenAI API (`gpt-4o-mini`) con *Prompt Engineering* y salida JSON estructurada.
* **Contenedores:** Docker & Docker Compose.
* **CI/CD:** GitHub Actions (`pytest` + validación de build de imágenes).
* **Frontend:** Streamlit + Plotly + SQLite.

## ▶️ Ejecución Rápida
1. Clonar el repositorio:
   ```bash
   git clone https://github.com/TU-USUARIO/coldguard-ai.git
   cd coldguard-ai
   ```
2. Configurar la variable `OPENAI_API_KEY` en un archivo `.env`.
3. Levantar los servicios:
   ```bash
   docker compose up --build -d
   ```
4. Abrir el dashboard en el navegador: `http://localhost:8501`
```

---

## 🐙 3. Creación y Subida del Repositorio a GitHub

Sigue estos pasos para subir el código y activar automáticamente el flujo de **CI/CD**:

1. Ingresa a [GitHub](https://github.com) e inicia sesión.
2. Haz clic en el botón **New** (Nuevo repositorio).
3. Asigna el nombre **`coldguard-ai`**, déjalo como **Public** y **NO** marques las casillas de *Add a README* ni *.gitignore* (ya los creaste localmente). Haz clic en **Create repository**.
4. Abre una terminal (PowerShell, CMD o Bash) dentro de tu carpeta `coldguard-ai` y ejecuta:

```bash
# Inicializar repositorio local
git init

# Agregar todos los archivos (el .gitignore protegerá tu .env)
git add .

# Crear el primer commit
git commit -m "feat: estructura inicial ColdGuard AI con IoT, IA y Docker"

# Renombrar rama principal a main
git branch -M main

# Vincular con tu repositorio remoto (reemplaza TU-USUARIO por tu usuario real de GitHub)
git remote add origin https://github.com/TU-USUARIO/coldguard-ai.git

# Subir el código
git push -u origin main
```

5. **Verificar CI/CD:** Ve a la pestaña **Actions** en tu repositorio de GitHub. Verás el workflow *ColdGuard AI - CI/CD Pipeline* ejecutándose hasta mostrar un check verde (**✔**).

---

## 🐳 4. Despliegue Local con Docker

Asegúrate de tener **Docker Desktop** abierto y corriendo en tu computadora. Luego ejecuta los siguientes comandos en la terminal dentro de `coldguard-ai`:

### Levantar todos los contenedores
```bash
docker compose up --build -d
```

### Comandos útiles de monitoreo y depuración
* **Ver estado de los 4 contenedores:**
  ```bash
  docker ps
  ```
* **Ver logs del sensor IoT en vivo:**
  ```bash
  docker logs coldguard_iot -f
  ```
* **Ver logs del procesador de IA:**
  ```bash
  docker logs coldguard_backend -f
  ```
* **Detener y limpiar contenedores al terminar:**
  ```bash
  docker compose down
  ```

---

## 📸 5. Checklist de Capturas para el Informe Técnico

Una vez levantado el sistema y subido a GitHub, toma las siguientes capturas en orden para insertarlas en los espacios reservados de tu informe:

- [ ] **Evidencia 1 (Diagrama de Arquitectura):** Esquema visual hecho en Draw.io o Canva mostrando los 4 contenedores (`iot_simulator`, `mosquitto`, `backend_ai`, `frontend`) y la conexión con OpenAI y GitHub Actions.
- [ ] **Evidencia 2 (Nodo IoT en ejecución):** Captura de la terminal ejecutando `docker logs coldguard_iot --tail 15` mostrando los paquetes JSON enviándose cada 3 segundos.
- [ ] **Evidencia 3 (Prompt Engineering):** Captura de pantalla de tu editor de código mostrando el archivo `backend_ai/prompts.py` con el `SYSTEM_PROMPT` y el formato JSON.
- [ ] **Evidencia 4 (Docker + CI/CD):**
  - *4a:* Terminal con `docker ps` mostrando los 4 contenedores con estado `Up`.
  - *4b:* Pestaña **Actions** en GitHub mostrando el pipeline completado con check verde (**✔**).
- [ ] **Evidencia 5 (Dashboard en Operación Normal):** Captura completa de `http://localhost:8501` con temperatura estable entre `2.0°C` y `8.0°C` (indicadores en verde/óptimo).
- [ ] **Evidencia 6 (Detección de Anomalía y Diagnóstico IA):** Haz clic en el botón **"🚨 Simular Fallo Térmico"** en la barra lateral del dashboard, espera unos 8 segundos a que la temperatura supere los `8.0°C` y captura la pantalla mostrando la alerta roja y las recomendaciones de la IA.