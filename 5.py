# ZADANIE P5: System binarny używa dwóch symboli do reprezentowania liczby: 0 i 1. 
# Zdefiniuj funkcję f(binary_num), która zwraca True, jeśli podana jest prawidłową liczbą binarną, 
# lub False w przeciwnym wypadku.

def f(binary_num):
    """
    Sprawdza, czy podany ciąg znaków jest prawidłową liczbą binarną (składa się
    wyłącznie ze znaków '0' i '1' i nie jest pusty).
    """
    # Musi być niepusty
    if not binary_num:
        is_binary = False
    else:
        # Sprawdzamy, czy wszystkie znaki należą do zbioru {'0', '1'}
        is_binary = all(char in '01' for char in binary_num)
        
    print(f"\n[ZADANIE P5] Ciąg znaków: '{binary_num}'")
    print(f"  Czy jest binarny?: {is_binary}")
    return is_binary

# Przykłady użycia:
f("101101")      # Oczekiwany wynik: True
f("1311a10100")  # Oczekiwany wynik: False
f("")            # Oczekiwany wynik: False