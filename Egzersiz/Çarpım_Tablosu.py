print(""" 
****************
Çarpım Tablosu Programı
****************
""")

liste = range(1,11)

for i in liste:
    print("*************************")
    for j in range(1,11):
        print("{} x {} = " .format(i,j), i*j)
