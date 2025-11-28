# ZADANIE P4: Numer karty kredytowej składa się z 16 cyfr. Zdefiniuj funkcję f(card_number), 
# która maskuje numer karty, w którym widoczne są tylko pierwsze dwie i ostatnie cztery cyfry numeru karty. 
# Pozostałe cyfry numeru karty są zastępowane gwiazdką.

def f(card_number):
    """
    Maskuje numer karty kredytowej, pozostawiając widoczne pierwsze 2 i ostatnie 4 cyfry.
    """
    if len(card_number) < 6:
        result = "BŁĄD: Numer karty jest za krótki do maskowania."
        print(f"\n[ZADANIE P4] Numer wejściowy: '{card_number}'")
        print(f"  Wynik: {result}")
        return card_number

    # Definicja widocznych części za pomocą slice'owania
    prefix = card_number[:2]
    suffix = card_number[-4:]
    
    # Obliczenie długości części maskowanej i utworzenie ciągu gwiazdek
    masked_length = len(card_number) - 6
    masked_part = '*' * masked_length
    
    # Łączenie wszystkich części
    masked_number = prefix + masked_part + suffix
    
    print(f"\n[ZADANIE P4] Numer wejściowy: '{card_number}'")
    print(f"  Zamaskowany numer: {masked_number}")
    return masked_number

# Przykłady użycia:
f("5290312400019022") # Oczekiwany wynik: "52**********9022"
f("1234567890123456")