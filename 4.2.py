def f(card_number):
    if len(card_number) != 16:
        return "Error : Cast Must have 16 digits"
    start = card_number[:2]
    end = card_number[-4:]
    middle = '*' * 10
    middle_number = start + middle + end
    return middle_number 
f("5290312400019022")
numer_karty = "5290312400019022"

#wynik = f(numer_karty)
#print(f"Oryginał: {numer_karty}")
#print(f"Wynik f(\"{numer_karty}\") zwraca: \"{wynik}\"")