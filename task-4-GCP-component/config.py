from dotenv import load_dotenv
import os

# Load variables from .env file
load_dotenv()

# GCP Configuration
PROJECT_ID = os.getenv("GCP_PROJECT", "macro-project-a3t7")
REGION = os.getenv("DATAFLOW_REGION", "asia-south1")
BUCKET = os.getenv("GCS_BUCKET", "macro_bucket")

# Optional: helper paths
RAW_DATA_PATH = f"gs://{BUCKET}/raw/"
PROCESSED_DATA_PATH = f"gs://{BUCKET}/processed/"

