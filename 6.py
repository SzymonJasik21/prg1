# ZADANIE P6: Zdefiniuj funkcję f(number, even), która oblicza sumę cyfr liczby. 
# Gdy wartość parametru even wynosi True, funkcja zwraca sumę cyfr parzystych. 
# Gdy wartość parametru even wynosi False, funkcja zwraca sumę cyfr nieparzystych.

def f(number, even):
    """
    Oblicza sumę cyfr w liczbie. Sumuje tylko cyfry parzyste (even=True) 
    lub tylko cyfry nieparzyste (even=False).
    """
    number_str = str(number)
    digit_sum = 0
    
    print(f"\n[ZADANIE P6] Liczba: {number}, even={even} (True=Parzyste, False=Nieparzyste)")
    
    filtered_digits = []

    for char in number_str:
        digit = int(char)
        
        # Sprawdzamy parzystość cyfry
        is_digit_even = (digit % 2 == 0)
        
        # Jeśli parzystość cyfry jest zgodna z wymaganym filtrem (parametrem 'even')
        if even == is_digit_even:
            digit_sum += digit
            filtered_digits.append(digit)
            
    print(f"  Cyfry wzięte do sumy: {filtered_digits}")
    print(f"  Ostateczna suma: {digit_sum}")
    return digit_sum

# Przykłady użycia:
f(48, True)   # Oczekiwany wynik: 12 (4 + 8)
f(48, False)  # Oczekiwany wynik: 0 
f(12345, True) # Oczekiwany wynik: 6 (2 + 4)
f(1357, False) # Oczekiwany wynik: 16 (1 + 3 + 5 + 7)