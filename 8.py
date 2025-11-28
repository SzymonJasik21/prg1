# ZADANIE P8: Palindrom to wyrażenie, które brzmi tak samo, gdy jest czytane od tyłu. 
# Zdefiniuj funkcję f(palindrom), która zwraca True, jeśli wyrażenie jest palindromem, 
# lub False w przeciwnym wypadku.

def f(text):
    """
    Sprawdza, czy podany ciąg znaków jest palindromem.
    Usuwa spacje i konwertuje na małe litery przed porównaniem.
    """
    
    # 1. Czyszczenie tekstu: usunięcie spacji i konwersja na małe litery (ignorowanie wielkości liter)
    cleaned_text = text.lower().replace(" ", "").replace("-", "") 

    # 2. Porównanie oryginalnego tekstu z odwróconym
    # [::-1] to Pythonowy sposób na odwrócenie ciągu znaków
    is_palindrome = cleaned_text == cleaned_text[::-1]

    print(f"\n[ZADANIE P8] Tekst wejściowy: '{text}'")
    print(f"  Czy jest palindromem?: {is_palindrome}")
    return is_palindrome

# Przykłady użycia:
f("radar")          # Oczekiwany wynik: True
f("12-11-21")        # Oczekiwany wynik: True (po usunięciu myślników)
f("book")           # Oczekiwany wynik: False
f("Kajak")          # Oczekiwany wynik: True (po konwersji na małe litery)