class SzyfrCezara:
    def __init__(self, tekst_jawny: str, klucz: int):
        """Konstruktor klasy — przyjmuje tekst jawny i klucz szyfrowania."""
        self.tekst_jawny = tekst_jawny
        self.klucz = klucz

    def szyfruj(self) -> str:
        """Szyfruje tekst jawny szyfrem Cezara i zwraca tekst zaszyfrowany."""
        wynik = ""
        przesuniecie = self.klucz % 26  

        for znak in self.tekst_jawny:
            if znak == " ":  
                wynik += " "
            elif 'a' <= znak <= 'z':  
                kod = ord(znak) 
                nowy_kod = ((kod - 97 + przesuniecie) % 26) + 97
                wynik += chr(nowy_kod)
            else:
                wynik += znak

        return wynik


def main():
    print("=== Szyfr Cezara ===")

    tekst = input("Podaj tekst jawny (tylko małe litery i spacje): ")
    try:
        klucz = int(input("Podaj klucz szyfrowania (liczba całkowita): "))
    except ValueError:
        print("Błąd: klucz musi być liczbą całkowitą!")
        return

    szyfr = SzyfrCezara(tekst, klucz)
    wynik = szyfr.szyfruj()

    print("\nTekst jawny:      ", tekst)
    print("Klucz szyfrowania:", klucz)
    print("Tekst zaszyfrowany:", wynik)

import unittest

class TestSzyfrCezara(unittest.TestCase):
    def test_szyfrowanie_dodatni(self):
        self.assertEqual(SzyfrCezara("abc", 3).szyfruj(), "def")

    def test_szyfrowanie_ujemny(self):
        self.assertEqual(SzyfrCezara("abc", -3).szyfruj(), "xyz")

    def test_szyfrowanie_z_spacja(self):
        self.assertEqual(SzyfrCezara("ala ma kota", 3).szyfruj(), "dod pd nrwd")

    def test_duzy_klucz(self):
        self.assertEqual(SzyfrCezara("xyz", 29).szyfruj(), "abc")

    def test_klucz_zero(self):
        self.assertEqual(SzyfrCezara("python", 0).szyfruj(), "python")


if __name__ == "__main__":
    main()

