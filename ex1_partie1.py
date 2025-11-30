from pathlib import Path
from datetime import datetime

class TempFileWriter:
    def __enter__(self):
        self.filepath = Path("temp.txt")
        self.f = self.filepath.open("w")
        print(f"[LOG] Fichier {self.filepath} ouvert à {datetime.now()}")
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.f.close()
        self.filepath.unlink()
        print(f"[LOG] Fichier {self.filepath} fermé et supprimé à {datetime.now()}")
        if exc_type:
            print(f"[ERREUR] {exc_type.__name__}: {exc_val}")
        return False

with TempFileWriter() as f:
    f.write("Contenu temporaire\n")
