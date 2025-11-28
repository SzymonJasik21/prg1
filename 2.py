# ZADANIE P2: Zdefiniuj funkcję f(n1,n2,n3), która zwraca True, jeśli wszystkie trzy liczby 
# n1,n2,n3 są różne lub False w przeciwnym wypadku.

def f(n1, n2, n3):
    """
    Sprawdza, czy wszystkie trzy podane liczby są parami różne.
    """
    # Sprawdzenie, czy n1 różni się od n2 i n3, oraz czy n2 różni się od n3
    result = (n1 != n2) and (n1 != n3) and (n2 != n3)
    
    print(f"\n[ZADANIE P2] Sprawdzenie różności liczb: {n1}, {n2}, {n3}")
    print(f"  Wynik: {result}")
    return result

# Przykłady użycia:
f(4, 8, 5)  # Oczekiwany wynik: True
f(2, 9, 2)  # Oczekiwany wynik: False