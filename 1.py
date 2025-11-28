def f(amount_to_pay):
    """
    Oblicza minimalną liczbę monet (5, 2, 1 zł) potrzebnych do zapłaty
    danej kwoty.
    
    Zwraca:
        int: Minimalna liczba monet.
    """
    
    # Dostępne nominały monet, posortowane malejąco
    coins = [5, 2, 1] 
    
    total_count = 0 
    remaining_amount = amount_to_pay 

    # Iteracja przez nominały
    for coin in coins:
        # Obliczamy, ile monet danego nominału możemy użyć
        num_coins = remaining_amount // coin
        
        # Dodajemy obliczoną liczbę monet do sumy całkowitej
        total_count += num_coins
        
        # Aktualizujemy pozostałą kwotę
        remaining_amount -= num_coins * coin
        
        # Zabezpieczenie: jeśli kwota została w całości zapłacona, przerywamy pętlę
        if remaining_amount == 0:
            break
            
    return total_count

# --- Przykłady testowe (dla weryfikacji) ---

#print(f(23)) # Oczekiwano 6
#print(f(8))  # Oczekiwano 3
#print(f(1))  # Oczekiwano 1
#print(f(7))  # Oczekiwano 3 (5+2) 