import logging, os, re
from datetime import datetime

def setup_logger(log_file_name: str):
  """
  Configures the logger to save logs in a ./logs folder with a timestamped filename.
  """
  os.makedirs("logs", exist_ok=True)  # Create the logs folder if it doesn't exist
  log_filename = datetime.now().strftime(f"logs/%Y-%m-%d_%H-%M-%S_{log_file_name}.log")
  logging.basicConfig(
    filename=log_filename,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
  )

def to_camel(s: str) -> str:
    parts: list[str] = re.findall(r"[0-9A-Za-zÀ-ÖØ-öø-ÿ]+", s)
    if not parts:
      return ""
    return parts[0].lower() + "".join(p.capitalize() for p in parts[1:])