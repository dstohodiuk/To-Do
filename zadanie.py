from abc import ABC, abstractmethod
from typing import Dict

class Zadanie(ABC):
    """Abstrakcyjna klasa bazowa dla wszystkich zadań"""

    def __init__(self, tytul: str):
        self._tytul = tytul
        self._wykonane = False

    def oznacz_wykonane(self) -> None:
        self._wykonane = True

    @abstractmethod
    def wyswietl(self) -> str:
        pass

    @abstractmethod
    def do_slownika(self) -> Dict:
        pass


class ProsteZadanie(Zadanie):
    """Zwykłe zadanie bez terminu"""

    def wyswietl(self) -> str:
        return f"[{'X' if self._wykonane else ' '}] {self._tytul}"

    def do_slownika(self) -> Dict:
        return {
            "typ": "proste",
            "tytul": self._tytul,
            "wykonane": self._wykonane
        }


class ZadanieZTerminem(Zadanie):
    """Zadanie z terminem"""

    def __init__(self, tytul: str, termin: str):
        super().__init__(tytul)
        self._termin = termin

    def wyswietl(self) -> str:
        return f"[{'X' if self._wykonane else ' '}] {self._tytul} (do: {self._termin})"

    def do_slownika(self) -> Dict:
        return {
            "typ": "termin",
            "tytul": self._tytul,
            "termin": self._termin,
            "wykonane": self._wykonane
        }