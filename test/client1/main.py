import sys
from pathlib import Path

sys.pycache_prefix = str(Path(__file__).resolve().parent / "build" / "pycache")

import config
from dotenv import load_dotenv

load_dotenv()  
print(config.ROOT);
