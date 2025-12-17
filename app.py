import threading
from ingestion.ws_client import start_ws
import os

threading.Thread(target=start_ws, daemon=True).start()

os.system("streamlit run frontend/dashboard.py")
