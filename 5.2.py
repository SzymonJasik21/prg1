def f(binary_number):
    for digit in binary_number:
        if digit != '0' and digit != '1':
            return False
    return True

f("101101")
f("1311a10100")

#wynik_1 = f("101101")
#print(f'f("101101") zwraca'+ " " + str(wynik_1))

#wynik_2 = f("1311a10100")
#print(f'f("1311a10100") zwraca' + " " + str(wynik_2))

    