import os

# Base directory of the project it is src folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Parent Folder Dir paths
DATA_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "data"))
ARTIFACTS_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "artifacts"))
MODELS_DIR = os.path.join(BASE_DIR, "models")
NOTEBOOKS_DIR = os.path.join(BASE_DIR, "notebooks")
PREPROCESS_DIR = os.path.join(BASE_DIR, "preprocess")
UTILS_DIR = os.path.join(BASE_DIR, "utils")

# Data Dir
RAW_DIR = os.path.join(DATA_DIR, "raw")
PROCESSED_DIR = os.path.join(DATA_DIR, "processed")

# Notebooks Path
TEST_NOTE_PATH = os.path.join(NOTEBOOKS_DIR, "test1.ipynb")