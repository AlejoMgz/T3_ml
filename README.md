# t3_ml

Colección de proyectos de **Machine Learning** desarrollados como parte de la formación ADSO (Ficha 3494620). Reúne carga de datos, visión por computador, un chatbot de Telegram, un modelo de regresión lineal desplegable y un modelo de random forest para clasificación clínica.

- 🌐 **Repositorio:** <https://github.com/AlejoMgz/T3_ml>
- 🚀 **Demo en vivo (linear_regression):** <https://t3ml-production-92340371.up.railway.app>
- 🩺 **Demo en vivo (random_forest):** <https://randomforest-production-9aee60a9.up.railway.app>

---

## Contenido

| Módulo | Tecnología | Descripción |
|---|---|---|
| `data_load/` | pandas, Jupyter | Cuadernos de carga de datos (Excel, CSV, API y web scraping). |
| `ml_models/linear_regression/` | FastAPI + scikit-learn + frontend estático | **Aurum**, tasador de viviendas por área (m²). Listo para desplegar en Railway. |
| `ml_models/random_forest/` | scikit-learn + Streamlit | Sistema de apoyo al diagnóstico clínico con 34 variables. |
| `ml_models/computer_vision/` | OpenCV | Detección de rostros en vivo desde la cámara con guardado de capturas. |
| `ml_models/chatbot/` | pyTelegramBotAPI | Chatbot básico de Telegram. |
| `web/` + `index.html` | OpenCV.js | Página web con detección facial en el navegador. |

---

## Estructura

```
t3_ml/
├── data_load/
│   ├── 1.load_excel.ipynb
│   ├── 2.load_csv.ipynb
│   ├── 3.load_api.ipynb
│   ├── 4.load_webscraping.ipynb
│   └── data/
│       ├── dataset_ventas.csv
│       └── dataset_ventas.xlsx
├── ml_models/
│   ├── chatbot/
│   │   ├── bot.py
│   │   ├── requirements.txt
│   │   ├── Dockerfile
│   │   ├── railway.json
│   │   └── .env.example
│   ├── computer_vision/
│   │   └── main.ipynb
│   ├── linear_regression/
│   │   ├── backend/          # API FastAPI
│   │   ├── frontend/         # Interfaz estática
│   │   ├── Dockerfile        # Servicio único (API + frontend)
│   │   └── railway.json
│   └── random_forest/
│       ├── 1.Crear_Dataset_Mejorado.py
│       ├── 2.Entrenar_modelo.py
│       ├── 3.Predecir_enfermedad.py
│       ├── Dockerfile        # App Streamlit
│       ├── railway.json
│       ├── data/
│       └── models/
├── web/
│   ├── opencv.js
│   └── haarcascade_frontalface_default.xml
├── index.html
├── requirements.txt
└── .gitignore
```

---

## Requisitos

- **Python 3.11** o superior (probado con 3.11).
- `pip`.
- Opcional: **Docker** y una cuenta en **Railway** para el despliegue.
- Opcional: cuenta de **Telegram** y un token de **BotFather** para el chatbot.

### Instalación del entorno

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

> Si PowerShell bloquea la activación, ejecuta primero:
> `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`

---

## Módulos

### 1. `linear_regression` — Aurum (tasador de viviendas)

Interfaz oscura con identidad propia ("Aurum") que consume una API de regresión lineal. El precio se calcula con `precio = β₀ + β₁ · área`.

**Demo desplegada:** <https://t3ml-production-92340371.up.railway.app>

**Ejecutar en local**

```powershell
cd ml_models/linear_regression

# Copiar el frontend para que FastAPI lo sirva en la misma URL
New-Item -ItemType Directory -Force backend/static | Out-Null
Copy-Item frontend/index.html backend/static/index.html
Copy-Item frontend/config.js backend/static/config.js

cd backend
uvicorn main:app --reload --port 8000
```

Abre <http://localhost:8000>.

**Endpoints**

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/api/health` | Estado del servicio. |
| `GET` | `/api/model-info` | Coeficiente, intercepto y muestras de entrenamiento. |
| `POST` | `/api/tasar` | Estima el precio. Cuerpo: `{ "area_m2": 95 }`. |

Ejemplo:

```powershell
curl -X POST http://localhost:8000/api/tasar `
  -H "Content-Type: application/json" `
  -d '{"area_m2":95}'
```

Respuesta:

```json
{
  "area_m2": 95.0,
  "valor_estimado_cop": 332500000,
  "valor_por_m2_cop": 3500000
}
```

Hay dos formas de servir la interfaz:

- **Servicio único (recomendado):** FastAPI sirve `backend/static/` en `/`. Es lo que usa el `Dockerfile` de `linear_regression/`.
- **Separada:** `frontend/` incluye su propio `Dockerfile` con nginx. En ese caso define la variable `API_URL` del frontend con la URL pública del backend y despliega dos servicios.

### 2. `random_forest` — Diagnóstico clínico

**Demo desplegada:** <https://randomforest-production-9aee60a9.up.railway.app>

```powershell
cd ml_models/random_forest
python 1.Crear_Dataset_Mejorado.py   # genera data/dataset_medico_ampliado.csv
python 2.Entrenar_modelo.py          # entrena y guarda models/modelo_random_forest_ampliado.pkl
streamlit run 3.Predecir_enfermedad.py
```

El dataset es sintético (5000 registros, 34 variables clínicas) y sirve como demostración; no debe usarse para diagnósticos reales.

### 3. `computer_vision` — Detección facial

Abre `ml_models/computer_vision/main.ipynb` y ejecuta las celdas. La cámara se abre en vivo con un rectángulo sobre cada rostro:

- **Q** para salir.
- **S** para guardar una captura en `ml_models/computer_vision/capturas/`.

### 4. `chatbot` — Telegram

1. Copia `.env.example` a `.env` y coloca tu token de BotFather:

   ```powershell
   cd ml_models/chatbot
   Copy-Item .env.example .env
   notepad .env
   ```

2. Ejecuta:

   ```powershell
   python bot.py
   ```

El token se lee de la variable `TELEGRAM_BOT_TOKEN`; **nunca** escribas el token dentro de `bot.py` ni lo subas al repositorio.

### 5. `web` — Detección facial en el navegador

Abre `index.html` con un servidor local (por ejemplo, la extensión *Live Server* de VS Code) para que OpenCV.js y el clasificador Haar puedan cargarse.

---

## Servicios desplegados

Proyecto de Railway: <https://railway.com/project/b8bcccc2-f918-4ba3-9236-daaecd433171>

| Servicio | Módulo | Estado | URL |
|---|---|---|---|
| `t3_ml` | `linear_regression` (Aurum) | 🟢 Online | <https://t3ml-production-92340371.up.railway.app> |
| `random_forest` | `random_forest` (Streamlit) | 🟢 Online | <https://randomforest-production-9aee60a9.up.railway.app> |
| `chatbot` | `chatbot` (Telegram) | ⚪ Sin desplegar | Requiere `TELEGRAM_BOT_TOKEN` |

Cada servicio se construye desde su propio `Dockerfile` y `railway.json`. El chatbot quedó preparado para desplegarse como *worker* en cuanto se configure el token.

---

## Despliegue en Railway

El módulo `linear_regression` está preparado como **un único servicio**: un `Dockerfile` instala FastAPI, copia el frontend en `backend/static/` y expone el puerto que Railway inyecta con `$PORT`. El healthcheck apunta a `/api/health`.

### Opción A — CLI de Railway

```powershell
npm install -g @railway/cli
railway login
cd ml_models/linear_regression
railway init          # crea el proyecto
railway up            # construye y despliega desde el Dockerfile
railway domain        # genera la URL pública
```

### Opción B — Desde GitHub

1. Sube el repositorio a GitHub.
2. En Railway: **New Project → Deploy from GitHub repo**.
3. Selecciona el repo y configura **Root Directory** = `ml_models/linear_regression`.
4. Railway detecta el `Dockerfile` y `railway.json` automáticamente.
5. En **Settings → Networking**, genera un dominio público.

No hace falta configurar variables de entorno: el servicio usa `PORT` automáticamente y el frontend llama a `/api/...` en el mismo origen.

### Random forest (Streamlit)

Se despliega como servicio independiente dentro del mismo proyecto:

```powershell
cd ml_models/random_forest
railway link -p <PROJECT_ID>
railway up --service random_forest
railway domain --service random_forest
```

El healthcheck es `/_stcore/health`.

### Chatbot (worker de Telegram)

```powershell
cd ml_models/chatbot
railway link -p <PROJECT_ID>
railway add --service chatbot
railway variable set TELEGRAM_BOT_TOKEN=<token> --service chatbot
railway up --service chatbot
```

Es un *worker* (no expone puerto). Sin `TELEGRAM_BOT_TOKEN` el servicio se detiene al arrancar.

---

## Seguridad

- **Nunca** subas `.env` ni tokens al repositorio (ya están en `.gitignore`).
- Si un token se expuso, revócalo en **BotFather** (`/revoke`) y genera uno nuevo.
- Las capturas de la cámara (`capturas/`) y la carpeta `_original_backup/` están excluidas del repositorio por privacidad y limpieza.

---

## Autor

**Farid Daniel Cotera Higuita** · Ficha 3494620 · ADSO
