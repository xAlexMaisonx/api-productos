# Usar una imagen oficial de Python ligera
FROM python:3.12-slim

# Establecer el directorio de trabajo dentro del contenedor
WORKDIR /workspace

# Instalar dependencias del sistema (necesarias para compilar drivers de PostgreSQL)
RUN apt-get update && apt-get install -y \
    libpq-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copiar el archivo de dependencias e instalarlas
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del código fuente del proyecto
COPY . .

# Exponer el puerto en el que correrá FastAPI
EXPOSE 8000

# Comando por defecto para iniciar el servidor
CMD ["fastapi", "run", "main.py", "--port", "8000", "--host", "0.0.0.0"]