"""Central configuration for local and cloud deployment."""

import os
import certifi

from dotenv import load_dotenv
from sqlalchemy.engine import URL

_BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

load_dotenv(os.path.join(_BASE_DIR, ".env"))

SECRET_KEY = os.environ.get("SECRET_KEY", "change-me")

SQLALCHEMY_TRACK_MODIFICATIONS = False

SQLALCHEMY_ENGINE_OPTIONS = {
    "pool_pre_ping": True,
    "pool_recycle": 3600
}

# Cloud database configuration
if os.environ.get("DB_SSL") == "1":

    SQLALCHEMY_DATABASE_URI = URL.create(
        drivername="mysql+mysqlconnector",
        username=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        host=os.environ["DB_HOST"],
        port=int(os.environ.get("DB_PORT", "4000")),
        database=os.environ["DB_NAME"]
    )

    SQLALCHEMY_ENGINE_OPTIONS["connect_args"] = {
        "ssl_ca": certifi.where(),
        "ssl_verify_cert": True,
        "ssl_verify_identity": True
    }

# Existing local database configuration
else:

    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "mysql://user:pass@localhost/dbname"
    )

# Existing Ollama and RAG configuration
OLLAMA_HOST = os.environ.get(
    "OLLAMA_HOST",
    "http://localhost:11434"
)

CHROMA_PATH = os.environ.get(
    "CHROMA_PATH",
    "./rag/chroma_db"
)