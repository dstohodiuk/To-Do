from menedzer import MenedzerZadan
from zadanie import ProsteZadanie, ZadanieZTerminem


def main():
    menedzer = MenedzerZadan()

    while True:
        print("\n1. Dodaj proste zadanie")
        print("2. Dodaj zadanie z terminem")
        print("3. Wyświetl zadania")
        print("4. Zakończ zadanie")
        print("5. Zapisz")
        print("6. Wczytaj")
        print("0. Wyjście")

        wybor = input("Wybierz: ")

        if wybor == "1":
            tytul = input("Tytuł: ")
            menedzer.dodaj_zadanie(ProsteZadanie(tytul))

        elif wybor == "2":
            tytul = input("Tytuł: ")
            termin = input("Termin: ")
            menedzer.dodaj_zadanie(ZadanieZTerminem(tytul, termin))

        elif wybor == "3":
            menedzer.wyswietl_zadania()

        elif wybor == "4":
            try:
                indeks = int(input("Indeks: "))
                menedzer.zakoncz_zadanie(indeks)
            except ValueError:
                print("Błąd: Musisz podać liczbę całkowitą!")

        elif wybor == "5":
            menedzer.zapisz_do_pliku("zadania.json")

        elif wybor == "6":
            menedzer.wczytaj_z_pliku("zadania.json")

        elif wybor == "0":
            break

        else:
            print("Nieprawidłowa opcja")


if __name__ == "__main__":
    main()
    