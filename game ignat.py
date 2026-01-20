


lista = ["busila ignat"]

def start():
    q = input("nume si prenume: ")
    if q in lista:
       print("error 1 este")
    w = int(input("varta: "))
    if w <= 18:
        print("minor")
        lista.append(w)
    elif w >= 18:
        print("adult")
        lista.append(q)
    else:
        print("error code 5")
        menu()

def delete():
    w = input("nume: ")
    if w in lista:
        lista.remove(w)
    else:
        print("error code 8")
        menu()

def menu():
    while True:
        print(lista)
        print("start = 1")
        print("delete = 2")
        e = int(input("numar: "))
        if e == 1:
            start()
        elif e == 2:
            delete()



menu()