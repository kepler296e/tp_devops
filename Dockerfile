# --- ETAPA 1: Builder ---
FROM python:3.11-slim as builder

WORKDIR /app
COPY requirements.txt .

# Creamos un entorno virtual dentro del builder e instalamos dependencias
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
RUN pip install --no-cache-dir -r requirements.txt


# --- ETAPA 2: Runner ---
FROM python:3.11-slim

WORKDIR /app

# Copiamos solo el entorno virtual ya compilado de la etapa anterior
COPY --from=builder /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Copiamos el código de nuestra app
COPY . .

# BUENA PRÁCTICA: Crear un usuario no-root por seguridad
RUN useradd -m appuser && chown -R appuser /app
USER appuser

# Exponemos el puerto
EXPOSE 8000

# Comando para iniciar la app
#CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
CMD ["newrelic-admin", "run-program", "uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]