

from pathlib import Path

# Automatically locate the folder containing config.py
PROJECT_DIR = Path(__file__).resolve().parent

# Define paths relative to the project folder to keep it dynamic so I dont 
# break my path and for collab to insert their own path to check codes
DATA_DIR = PROJECT_DIR / "data"
RESULTS_DIR = PROJECT_DIR / "results"



