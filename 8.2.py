def f(palindrom):
    basic_word = palindrom.replace("","").lower()
    reversed_word = basic_word[::-1]
    check_word = (basic_word == reversed_word)
    return check_word 
f("radar")
f("12-11-21") 
f("book")


#wynik_1 = f("radar")
#print(f'f("radar") zwraca {wynik_1}')

#wynik_2 = f("12-11-21")
#print(f'f("12-11-21") zwraca {wynik_2}') # "12-11-21" odwrócone to "12-11-21"

#wynik_3 = f("book")
#print(f'f("book") zwraca {wynik_3}')