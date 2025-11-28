def f(sentence):
    ascii_sum = 0
    for char in sentence:
        dzialanie = ord(char)
        ascii_sum += dzialanie
    check_ascii_sum = (ascii_sum % 3 == 0)
    return check_ascii_sum

#wynik_1 = f("hello world")
#print(f'f("hello world") zwraca {wynik_1}')

#wynik_2 = f("university")
#print(f'f("university") zwraca {wynik_2}')

#wynik_3 = f("student")
#print(f'f("student") zwraca {wynik_3}')