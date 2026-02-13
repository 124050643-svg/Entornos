# Proyecto sencillo: variables de entorno y despliegue en GitHub

Este proyecto de ejemplo cumple los requisitos solicitados:

- Archivo `.env` configurado (local, no subir a GitHub).
- Dependencias en `requirements.txt`.
- Aplicación mínima en `app.py` (Flask) que usa variables de entorno.
- `.gitignore` debe incluir `.env` (ya presente).

Instrucciones (Windows - PowerShell):

1) Crear entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2) Instalar dependencias:

```powershell
pip install -r requirements.txt
```

3) (Opcional) Si modificas dependencias, regenerar `requirements.txt`:

```powershell
pip freeze > requirements.txt
```

4) Ejecutar la aplicación:

```powershell
python app.py
```

Acceder a: http://127.0.0.1:8080 en tu navegador.

5) Git + GitHub (subir proyecto, asegurarse de no incluir `.env`):

```powershell
git init
git add .
git commit -m "Inicial: proyecto ejemplo con .env ignorado"
git branch -M main
git remote add origin https://github.com/USUARIO/REPO.git
git push -u origin main
```

Nota: Asegúrate de reemplazar `https://github.com/USUARIO/REPO.git` por la URL de tu repositorio.

Trabajo en equipo:

- No subir `.env` al repositorio: cada integrante debe crear su propio `.env` local.
- Compartir variables no sensibles (ej. nombres, configuración) en archivos de ejemplo como `env.example` si se desea.
- Para colaborar, crear ramas por tarea y abrir PRs hacia `main`.
