# ZADANIE P3: Tekst zawiera dowolną liczbę słów. Zdefiniuj funkcję f(name), która zwraca akronim 
# (pierwsze litery wszystkich słów).

def f(name):
    """
    Generuje akronim z podanego ciągu znaków (pierwsze litery każdego słowa).
    """
    # Dzielimy tekst na słowa, a następnie tworzymy listę składaną, 
    # która bierze pierwszą literę każdego słowa i konwertuje ją na wielką.
    words = name.split()
    first_letters = [word[0].upper() for word in words if word]
    
    # Łączymy litery w jeden ciąg
    acronym = "".join(first_letters)
    
    print(f"\n[ZADANIE P3] Tekst wejściowy: '{name}'")
    print(f"  Wygenerowany akronim: {acronym}")
    return acronym

# Przykłady użycia:
f("Internet of Things")      # Oczekiwany wynik: "IOT"
f("For Your Information")    # Oczekiwany wynik: "FYI"
f("Python")                  # Oczekiwany wynik: "P"