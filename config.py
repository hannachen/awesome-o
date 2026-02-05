import os
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).parent
KB_DATA_DIR = os.getenv('KB_DATA_DIR', BASE_DIR / 'knowledge_base')
DOCUMENTS_DIR = os.getenv('DOCUMENTS_DIR', BASE_DIR / 'documents')

# Model settings
EMBEDDING_MODEL = 'all-MiniLM-L6-v2'
LLM_MODEL = 'phi3:mini'

# ChromaDB settings
COLLECTION_NAME = 'household_kb'

# Chunking settings
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# Query settings
N_RESULTS = 3