from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

@contextmanager
def temp_file():
    path = Path("temp.txt")
    f = path.open("w")
    print(f"[LOG] Fichier {path} ouvert à {datetime.now()}")
    try:
        yield f
    finally:
        f.close()
        path.unlink()
        print(f"[LOG] Fichier {path} fermé et supprimé à {datetime.now()}")

with temp_file() as f:
    f.write("Autre test\n")
