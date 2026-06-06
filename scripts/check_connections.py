from sqlalchemy import create_engine, text
from opensearchpy import OpenSearch

from src.config.settings import settings


def check_postgres() -> bool:
    try:
        engine = create_engine(settings.postgres_url)

        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            return result.scalar() == 1

    except Exception as error:
        print(f"PostgreSQL error: {error}")
        return False


def check_opensearch() -> bool:
    try:
        client = OpenSearch(
            hosts=[
                {
                    "host": settings.opensearch_host,
                    "port": settings.opensearch_port,
                }
            ],
            use_ssl=settings.opensearch_use_ssl,
            verify_certs=settings.opensearch_verify_certs,
        )

        return client.ping()

    except Exception as error:
        print(f"OpenSearch error: {error}")
        return False


if __name__ == "__main__":
    print(f"PostgreSQL: {'OK' if check_postgres() else 'FAILED'}")
    print(f"OpenSearch: {'OK' if check_opensearch() else 'FAILED'}")