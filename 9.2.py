def f(sentence):
    litery = "aeiouy"
    count = 0
    for litera in sentence:
        if litera in litery:    
            count += 1 
    return count

#wynik_1 = f("water")
#print(f'f("water") zwraca {wynik_1}')

#wynik_2 = f("hello world")
#print(f'f("hello orld") zwraca {wynik_2}')

