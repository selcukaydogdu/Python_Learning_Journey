print(""" 
****************
Faktöriyel Bulma Programı

Çıkmak için q'ya basınız
****************
""")

while True:
    sayı = input("Sayı giriniz :")
    if (sayı == "q"):
        print("Programdan Çıkılıyor")
        break

    else :
        sayı = int(sayı)

        faktoriyel = 1

        for i in range(2,sayı+1) :
            faktoriyel *= i
        print( "Faktöriyel",faktoriyel)

