# API de Reconocimiento Facial (FastAPI + Python)

### 🚀 Instalación
```bash
git clone <repo>
cd reconocimiento-facial
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

### Ejecutar la API
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### 🔗 Endpoints
- `POST /register`: Registrar una nueva persona
- `POST /recognize`: Reconocer caras en una imagen
