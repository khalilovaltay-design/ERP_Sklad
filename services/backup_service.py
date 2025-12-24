# services/backup_service.py

import shutil
from datetime import datetime
from pathlib import Path
from database.db import DB_PATH

BASE_DIR = Path(DB_PATH).parent.parent
BACKUP_DIR = BASE_DIR / "backups"


def make_backup():
    BACKUP_DIR.mkdir(exist_ok=True)

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file = BACKUP_DIR / f"warehouse_backup_{ts}.db"

    shutil.copy(DB_PATH, backup_file)
