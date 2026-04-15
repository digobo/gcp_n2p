"""
Script de ejemplo para verificar la conexión a GCP y demostrar
el uso de BigQuery y Cloud Storage.
"""

from gcp_client import verify_connection, get_bigquery_client, get_storage_client


def demo_bigquery():
    """Ejemplo: listar datasets en BigQuery."""
    print("\n--- BigQuery ---")
    client = get_bigquery_client()
    datasets = list(client.list_datasets())
    if datasets:
        print(f"Datasets encontrados ({len(datasets)}):")
        for ds in datasets:
            print(f"  - {ds.dataset_id}")
    else:
        print("No hay datasets en este proyecto.")


def demo_storage():
    """Ejemplo: listar buckets en Cloud Storage."""
    print("\n--- Cloud Storage ---")
    client = get_storage_client()
    buckets = list(client.list_buckets())
    if buckets:
        print(f"Buckets encontrados ({len(buckets)}):")
        for bucket in buckets:
            print(f"  - {bucket.name}")
    else:
        print("No hay buckets en este proyecto.")


if __name__ == "__main__":
    print("=== Verificando conexion a GCP ===")

    if not verify_connection():
        print("\nRevisa el archivo .env y las instrucciones en SETUP.md")
        exit(1)

    print("\n=== Demos de servicios ===")

    try:
        demo_bigquery()
    except Exception as e:
        print(f"Error en BigQuery: {e}")

    try:
        demo_storage()
    except Exception as e:
        print(f"Error en Cloud Storage: {e}")

    print("\nConexion a GCP configurada exitosamente.")
