def f(n):
    if n <= 0:
        return 0
    if n == 1 or n == 2:
        return 1
    a = 0
    b = 1
    for i in range(2, n+1):
        a , b = b, a+b
    return a
f(5)
f(9)

#wynik_5 = f(5)
#wynik_9 = f(9)
#print(f"f(5) zwraca {wynik_5}")
#print(f"f(9) zwraca {wynik_9}")