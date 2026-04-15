"""
Módulo de conexión a Google Cloud Platform usando Service Account.
"""

import os
from dotenv import load_dotenv
from google.oauth2 import service_account
from google.auth.exceptions import DefaultCredentialsError

load_dotenv()


def get_credentials(scopes: list[str] | None = None):
    """
    Carga las credenciales desde el archivo JSON de la service account.

    Args:
        scopes: Lista de scopes de OAuth2. Si es None, usa los scopes por defecto de GCP.

    Returns:
        google.oauth2.service_account.Credentials

    Raises:
        FileNotFoundError: Si no se encuentra el archivo de credenciales.
        ValueError: Si la variable de entorno no está configurada.
    """
    credentials_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    if not credentials_path:
        raise ValueError(
            "La variable de entorno GOOGLE_APPLICATION_CREDENTIALS no está configurada. "
            "Copia .env.example a .env y completa los valores."
        )

    if not os.path.exists(credentials_path):
        raise FileNotFoundError(
            f"No se encontró el archivo de credenciales en: {credentials_path}\n"
            "Asegúrate de haber descargado el JSON de la service account."
        )

    if scopes:
        credentials = service_account.Credentials.from_service_account_file(
            credentials_path, scopes=scopes
        )
    else:
        credentials = service_account.Credentials.from_service_account_file(
            credentials_path
        )

    return credentials


def get_project_id() -> str:
    """Retorna el ID del proyecto configurado en .env."""
    project_id = os.getenv("GCP_PROJECT_ID")
    if not project_id:
        raise ValueError(
            "La variable de entorno GCP_PROJECT_ID no está configurada."
        )
    return project_id


def get_bigquery_client():
    """Retorna un cliente de BigQuery autenticado."""
    from google.cloud import bigquery

    credentials = get_credentials()
    project_id = get_project_id()
    return bigquery.Client(credentials=credentials, project=project_id)


def get_storage_client():
    """Retorna un cliente de Cloud Storage autenticado."""
    from google.cloud import storage

    credentials = get_credentials()
    project_id = get_project_id()
    return storage.Client(credentials=credentials, project=project_id)


def get_pubsub_publisher():
    """Retorna un cliente Publisher de Pub/Sub autenticado."""
    from google.cloud import pubsub_v1

    credentials = get_credentials()
    return pubsub_v1.PublisherClient(credentials=credentials)


def get_pubsub_subscriber():
    """Retorna un cliente Subscriber de Pub/Sub autenticado."""
    from google.cloud import pubsub_v1

    credentials = get_credentials()
    return pubsub_v1.SubscriberClient(credentials=credentials)


def verify_connection() -> bool:
    """
    Verifica que la conexión a GCP funciona correctamente.

    Returns:
        True si la conexión es exitosa, False en caso contrario.
    """
    try:
        credentials = get_credentials()
        project_id = get_project_id()
        print(f"Credenciales cargadas correctamente.")
        print(f"Service Account: {credentials.service_account_email}")
        print(f"Proyecto: {project_id}")
        return True
    except (ValueError, FileNotFoundError, DefaultCredentialsError) as e:
        print(f"Error de conexion: {e}")
        return False
