def f(name):
    words = name.split()
    acronym = ""
    for word in words:
        if word != "":
            acronym += word[0].upper()
    #print(f"{acronym}")
    return acronym
f("Internet of Things")
f("For Your Information")
f("Python")
