from dataclasses import dataclass, asdict
import json

@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self) -> str:
        """Sérialise l'objet Livre en JSON."""
        return json.dumps(asdict(self), ensure_ascii=False)

    def promo(self, prix_reduit: float) -> "Livre":
        """
        Retourne un nouveau Livre avec un prix réduit,
        sans modifier l'objet original (immutabilité respectée).
        """
        return Livre(self.titre, self.auteur, self.annee, prix_reduit)

    @staticmethod
    def from_json(json_str: str) -> "Livre":
        """
        Reconstruit un Livre à partir d'une chaîne JSON.
        """
        data = json.loads(json_str)
        return Livre(**data)

    def __lt__(self, other: "Livre") -> bool:
        """
        Compare deux livres selon leur prix (ordre croissant).
        """
        if not isinstance(other, Livre):
            return NotImplemented
        return self.prix < other.prix


if __name__ == "__main__":
    livre1 = Livre("1984", "George Orwell", 1949, 9.90)
    print(livre1.to_json())

    livre2 = livre1.promo(7.90)
    print(livre2.to_json())

    json_str = '{"titre": "Le Petit Prince", "auteur": "Antoine de Saint-Exupéry", "annee": 1943, "prix": 12.5}'
    livre3 = Livre.from_json(json_str)
    print(livre3)

    print(livre2 < livre3)  # True si livre2 est moins cher que livre3
