# ZADANIE P7: Zdefiniuj funkcję f(n), która zwraca n-tą wartość ciągu Fibonacciego. 
# Ciąg jest zdefiniowany następująco: pierwsza wartość ciągu to 0, druga wartość to 1. 
# Każda kolejna wartość jest sumą dwóch poprzednich.

def f(n):
    """
    Oblicza n-tą wartość ciągu Fibonacciego (indeksowanie od 1).
    F(1) = 0, F(2) = 1, F(3) = 1, F(4) = 2, ...
    """
    
    print(f"\n[ZADANIE P7] Obliczanie {n}-tej wartości ciągu Fibonacciego.")
    
    if n <= 0:
        print("  Błąd: Liczba n musi być dodatnia.")
        return None
    if n == 1:
        result = 0
    elif n == 2:
        result = 1
    else:
        # Użycie pętli do iteracyjnego obliczenia wartości
        a, b = 0, 1
        # Pętla wykonuje się n-2 razy, ponieważ mamy już F(1) i F(2)
        for _ in range(3, n + 1):
            a, b = b, a + b
        result = b

    print(f"  {n}-ta wartość ciągu Fibonacciego: {result}")
    return result

# Przykłady użycia:
f(6)  # Oczekiwany wynik: 5 (Ciąg: 0, 1, 1, 2, 3, 5)
f(10) # Oczekiwany wynik: 34 (Ciąg: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34)