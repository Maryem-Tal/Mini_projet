import csv
from datetime import datetime
from pathlib import Path

class BatchProcessor:
    def __init__(self, chemin_csv, chemin_log="journal.log"):
        self.chemin_csv = Path(chemin_csv)
        self.chemin_log = Path(chemin_log)
        self.csv_file = None
        self.log_file = None
        self.reader = None

    def __enter__(self):
        try:
            self.csv_file = self.chemin_csv.open("r", newline="", encoding="utf-8")
            self.reader = csv.reader(self.csv_file)
            self.log_file = self.chemin_log.open("a", encoding="utf-8")
            self._log(f"--- Début du traitement du fichier {self.chemin_csv} ---")
            return self
        except Exception as e:
            raise RuntimeError(f"Erreur lors de l'ouverture des fichiers : {e}")

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.log_file:
            if exc_type:
                self._log(f"[ERREUR] {exc_type.__name__}: {exc_val}")
            self._log(f"--- Fin du traitement du fichier {self.chemin_csv} ---\n")
        if self.csv_file:
            self.csv_file.close()
        if self.log_file:
            self.log_file.close()
        return False

    def _log(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.log_file.write(f"[{timestamp}] {message}\n")

    def traiter(self):
        for i, ligne in enumerate(self.reader, start=1):
            try:
                if not ligne:
                    raise ValueError("Ligne vide détectée")
                self._log(f"Début traitement ligne {i}: {ligne}")
                print(f"Traitement simulé: {ligne}")
                self._log(f"Fin traitement ligne {i}")
            except Exception as e:
                self._log(f"[ERREUR] Ligne {i}: {e}")

# Exemple d’utilisation
with BatchProcessor("operations.csv") as bp:
    bp.traiter()
