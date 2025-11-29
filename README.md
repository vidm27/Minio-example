# 🚀 MinIO en 60 Segundos | Short de YouTube

## ¿Qué es MinIO?

**MinIO** es un servidor de almacenamiento de objetos **compatible con AWS S3** que puedes ejecutar en tu propia infraestructura. Perfecto para desarrollo local, pruebas o producción.

---

## ⚡ Inicio Rápido (3 Pasos)

### 1️⃣ Levantar MinIO con Docker

```bash
docker-compose up -d
```

### 2️⃣ Acceder a la Consola Web

🌐 **URL:** http://localhost:9001  
👤 **Usuario:** `minioadmin`  
🔑 **Contraseña:** `minioadmin`

### 3️⃣ Usar desde Python

```bash
# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
export MINIO_ENDPOINT=http://localhost:9000
export MINIO_ROOT_USER=minioadmin
export MINIO_ROOT_PASSWORD=minioadmin
export MINIO_REGION=us-east-1
export MINIO_BUCKET_NAME=test-bucket

# Ejecutar ejemplo
python main.py
```

---

## 📋 Configuración

### Variables de Entorno

Crea un archivo `.env`:

```env
MINIO_ENDPOINT=http://localhost:9000
MINIO_ROOT_USER=minioadmin
MINIO_ROOT_PASSWORD=minioadmin
MINIO_REGION=us-east-1
MINIO_BUCKET_NAME=test-bucket
```

### Docker Compose

El `docker-compose.yml` incluye:
- ✅ **Puerto 9000:** API S3
- ✅ **Puerto 9001:** Consola Web
- ✅ **Persistencia:** Volumen Docker
- ✅ **Healthcheck:** Monitoreo automático

---

## 🎯 Casos de Uso

- 🧪 **Desarrollo Local:** Reemplazar S3 en pruebas
- 📦 **Backup:** Almacenamiento de respaldos
- 🖼️ **Media Storage:** Imágenes, videos, documentos
- 🔄 **CI/CD:** Artefactos de build

---

## 💡 Ejemplo de Código

```python
from minio_client import MinioClient

# Crear cliente
client = MinioClient()

# Subir archivo
client.upload_file("archivo.csv", "mi-bucket", "archivo.csv")

# Descargar archivo
client.download_file("mi-bucket", "archivo.csv", "descargado.csv")

# Listar buckets
client.list_buckets()

# Listar objetos
client.list_objects("mi-bucket")
```

---

## 🔧 Comandos Útiles

```bash
# Ver logs
docker-compose logs -f minio

# Detener servicio
docker-compose down

# Detener y eliminar datos
docker-compose down -v

# Reiniciar servicio
docker-compose restart
```

---

## 📚 Recursos

- 📖 [Documentación Oficial](https://min.io/docs/)
- 🐍 [SDK Python (boto3)](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
- 🎥 [Tutorial Completo](#) ← Tu video aquí

---

## ⚠️ Nota de Seguridad

⚠️ **Para producción:** Cambia las credenciales por defecto (`minioadmin/minioadmin`) usando variables de entorno o un archivo `.env`.

---

## 🎬 Guion para el Short

### 0-5s | Hook
> "¿S3 es muy caro? MinIO es gratis y compatible con S3. Te muestro cómo en 60 segundos."

### 5-20s | Problema
> "Necesitas almacenamiento de objetos para tu app, pero AWS S3 puede ser costoso en desarrollo."

### 20-35s | Solución
> "MinIO es compatible con S3 y funciona con Docker. Un comando y listo."

### 35-50s | Demo
> Mostrar:
> - `docker-compose up -d`
> - Consola web en localhost:9001
> - Código Python funcionando

### 50-60s | CTA
> "Todo el código está en GitHub. Like si te sirvió. Suscríbete para más."

---

## 📝 Notas para la Grabación

1. **0-3s:** Pantalla con título "MinIO en 60s"
2. **3-8s:** Mostrar docker-compose.yml
3. **8-15s:** Ejecutar `docker-compose up -d`
4. **15-25s:** Abrir consola web y crear bucket
5. **25-40s:** Mostrar código Python y ejecutarlo
6. **40-50s:** Resultado funcionando
7. **50-60s:** CTA final

---

**Hecho con ❤️ para desarrolladores**

# Minio-example
