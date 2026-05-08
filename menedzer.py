import json
from typing import List
from zadanie import Zadanie, ProsteZadanie, ZadanieZTerminem

class MenedzerZadan:
    """Zarządza kolekcją zadań"""

    def __init__(self):
        self._zadania: List[Zadanie] = []

    def dodaj_zadanie(self, zadanie: Zadanie) -> None:
        self._zadania.append(zadanie)

    def wyswietl_zadania(self) -> None:
        for i, zadanie in enumerate(self._zadania):
            print(f"{i}. {zadanie.wyswietl()}")

    def zakoncz_zadanie(self, indeks: int) -> None:
        try:
            self._zadania[indeks].oznacz_wykonane()
        except IndexError:
            print("Nieprawidłowy indeks")

    def zapisz_do_pliku(self, nazwa_pliku: str) -> None:
        dane = [zadanie.do_slownika() for zadanie in self._zadania]
        with open(nazwa_pliku, "w") as f:
            json.dump(dane, f)

    def wczytaj_z_pliku(self, nazwa_pliku: str) -> None:
        try:
            with open(nazwa_pliku, "r") as f:
                dane = json.load(f)

            self._zadania = []
            for element in dane:
                if element["typ"] == "proste":
                    zadanie = ProsteZadanie(element["tytul"])
                else:
                    zadanie = ZadanieZTerminem(element["tytul"], element["termin"])

                if element["wykonane"]:
                    zadanie.oznacz_wykonane()

                self._zadania.append(zadanie)

        except FileNotFoundError:
            print("Plik nie istnieje")


