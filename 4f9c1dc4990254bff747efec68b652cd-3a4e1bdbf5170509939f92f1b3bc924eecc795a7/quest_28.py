a = input("digite qualquer coisa: ")

try: 
    if a == int(a):
        print(f"o dobro do valor é {a*2}")
    elif a == float(a):
        print("a metade do valor é", a/2)
except ValueError:
    print("tipo invalido")