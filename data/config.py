import os
import sys
from pathlib import Path


if getattr(sys, 'frozen', False):
    ROOT_DIR = Path(sys.executable).parent.absolute()
else:
    ROOT_DIR = Path(__file__).parent.parent.absolute()

ABIS_DIR = ROOT_DIR / 'abis'
LOGS_DIR = ROOT_DIR / 'logs'

for directory in [ABIS_DIR, LOGS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

