# ZADANIE P10: Zdefiniuj funkcję f(sentence), która zwraca True, jeśli suma kodów ASCII 
# znaków w zdaniu jest podzielna przez 3 bez reszty lub False w przeciwnym wypadku.

def f(sentence):
    """
    Oblicza sumę kodów ASCII wszystkich znaków w zdaniu, a następnie 
    sprawdza, czy ta suma jest podzielna przez 3.
    """
    
    # 1. Obliczanie sumy kodów ASCII
    ascii_sum = 0
    
    # Użycie funkcji ord() dla każdego znaku
    for char in sentence:
        ascii_sum += ord(char)
        
    # 2. Sprawdzenie podzielności przez 3
    # Reszta z dzielenia przez 3 musi być równa 0
    is_divisible_by_3 = (ascii_sum % 3 == 0)

    print(f"\n[ZADANIE P10] Zdanie wejściowe: '{sentence}'")
    print(f"  Suma kodów ASCII: {ascii_sum}")
    print(f"  Czy suma jest podzielna przez 3?: {is_divisible_by_3}")
    return is_divisible_by_3

# Przykłady użycia:
f("hello world") # Oczekiwany wynik: True
f("university")  # Oczekiwany wynik: True
f("student")     # Oczekiwany wynik: False