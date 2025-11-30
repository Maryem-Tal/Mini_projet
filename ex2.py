from dataclasses import dataclass, asdict
import json

@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float  # doit être entre 0 et 10

    def __post_init__(self):
        if not (0 <= self.note <= 10):
            raise ValueError("La note doit être comprise entre 0 et 10.")

    def to_json(self) -> str:
        """Sérialise l'objet Film en JSON."""
        return json.dumps(asdict(self), ensure_ascii=False)

    def est_classique(self) -> bool:
        """Retourne True si le film est sorti avant 2000."""
        return self.annee < 2000

    @staticmethod
    def from_json(json_str: str) -> "Film":
        """Reconstruit un Film à partir d'une chaîne JSON."""
        data = json.loads(json_str)
        return Film(**data)

    def __lt__(self, other: "Film") -> bool:
        """Compare deux films selon leur note (ordre croissant)."""
        if not isinstance(other, Film):
            return NotImplemented
        return self.note < other.note


if __name__ == "__main__":
    film1 = Film("Inception", "Christopher Nolan", 2010, 8.8)
    print(film1.to_json())
    print("Est classique ?", film1.est_classique())

    film2 = Film("Matrix", "Wachowski", 1999, 9.0)
    print(film2.to_json())
    print("Est classique ?", film2.est_classique())

    # Comparaison par note
    print(film1 < film2)  # True si Inception a une note plus faible que Matrix

    # Reconstruction depuis JSON
    json_str = '{"titre": "Le Parrain", "realisateur": "Francis Ford Coppola", "annee": 1972, "note": 9.2}'
    film3 = Film.from_json(json_str)
    print(film3)
