# Configuracion de conexion a GCP

## Paso 1: Crear una Service Account en GCP

1. Ve a la [Consola de GCP](https://console.cloud.google.com/)
2. Selecciona tu proyecto (o crea uno nuevo)
3. En el menu lateral: **IAM y administracion** → **Cuentas de servicio**
4. Haz clic en **+ Crear cuenta de servicio**
5. Completa los datos:
   - **Nombre**: `gcp-n2p-connection` (o el nombre que prefieras)
   - **ID**: se autogenera
   - **Descripcion**: opcional
6. Haz clic en **Crear y continuar**

## Paso 2: Asignar roles a la Service Account

Agrega los roles segun los servicios que vayas a usar:

| Servicio        | Rol recomendado                    |
|-----------------|------------------------------------|
| BigQuery        | `BigQuery Data Viewer` + `BigQuery Job User` |
| Cloud Storage   | `Storage Object Viewer` o `Storage Admin` |
| Pub/Sub         | `Pub/Sub Editor`                   |
| Todos los servicios | `Editor` (solo para desarrollo) |

7. Selecciona el rol y haz clic en **Continuar** → **Listo**

## Paso 3: Descargar el JSON de credenciales

8. En la lista de cuentas de servicio, haz clic en la que acabas de crear
9. Ve a la pestana **Claves**
10. Haz clic en **Agregar clave** → **Crear clave nueva**
11. Selecciona formato **JSON** → **Crear**
12. Se descargara un archivo `.json` — **guardalo de forma segura**

## Paso 4: Configurar el proyecto

```bash
# 1. Copia el archivo JSON al directorio del proyecto
cp ~/Downloads/tu-proyecto-xxxx.json ./service_account.json

# 2. Crea el archivo .env desde el ejemplo
cp .env.example .env

# 3. Edita .env con tus valores
#    GOOGLE_APPLICATION_CREDENTIALS=./service_account.json
#    GCP_PROJECT_ID=tu-proyecto-id
```

## Paso 5: Instalar dependencias y verificar

```bash
# Crear entorno virtual (recomendado)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Instalar dependencias
pip install -r requirements.txt

# Verificar la conexion
python main.py
```

## Estructura del proyecto

```
gcp_n2p/
├── .gitignore          # Excluye credenciales y .env del repositorio
├── .env.example        # Plantilla de variables de entorno
├── .env                # Variables de entorno (NO commitear)
├── service_account.json # Credenciales GCP (NO commitear)
├── requirements.txt    # Dependencias Python
├── gcp_client.py       # Modulo de conexion a GCP
├── main.py             # Script de ejemplo y verificacion
└── SETUP.md            # Este archivo
```

## Uso del modulo gcp_client

```python
from gcp_client import get_bigquery_client, get_storage_client, verify_connection

# Verificar conexion
verify_connection()

# Usar BigQuery
bq = get_bigquery_client()
query = "SELECT * FROM `proyecto.dataset.tabla` LIMIT 10"
results = bq.query(query).result()

# Usar Cloud Storage
gcs = get_storage_client()
bucket = gcs.bucket("nombre-del-bucket")
blob = bucket.blob("archivo.txt")
contenido = blob.download_as_text()
```

## Seguridad importante

- **NUNCA** subas el archivo `service_account.json` a GitHub
- **NUNCA** subas el archivo `.env` a GitHub
- El `.gitignore` ya esta configurado para excluirlos
- Rota las claves periodicamente desde la consola de GCP
- Usa el principio de minimo privilegio: solo asigna los roles necesarios
