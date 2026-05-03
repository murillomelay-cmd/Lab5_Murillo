from pathlib import Path
import shutil
from datetime import datetime

student_id = "2025-0141"

source = Path.home() / "Documents" / "Activity_5_Exercises" / "intro.txt"
backup_folder = Path.home() / "Documents" / "Activity_5_Exercises" / f"backup_{student_id}"
backup_folder.mkdir(exist_ok=True)

if source.exists():
    time = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup = backup_folder / f"{source.stem}_{student_id}_{time}.txt"

    shutil.copy(source, backup)
    print("Backup saved:", backup.name)
else:
    print("File not found")