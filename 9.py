# ZADANIE P9: Zdefiniuj funkcję f(sentence), która dla danego zdania (tylko małe litery) 
# zwraca liczbę samogłosek (a, e, i, o, u) występujących w zdaniu.

def f(sentence):
    """
    Zlicza liczbę samogłosek (a, e, i, o, u) w podanym ciągu znaków. 
    Zakłada, że zdanie składa się tylko z małych liter, ale dodaje zabezpieczenie.
    """
    vowels = "aeiou"
    
    # Konwersja na małe litery na wszelki wypadek, chociaż polecenie mówi "tylko małe litery"
    cleaned_sentence = sentence.lower()
    
    # Lista składana zlicza wystąpienia znaków, które są samogłoskami
    count = sum(1 for char in cleaned_sentence if char in vowels)

    print(f"\n[ZADANIE P9] Zdanie wejściowe: '{sentence}'")
    print(f"  Liczba samogłosek: {count}")
    return count

# Przykłady użycia:
f("water")       # Oczekiwany wynik: 2 (a, e)
f("hello world") # Oczekiwany wynik: 3 (e, o, o)
f("university")  # Oczekiwany wynik: 5