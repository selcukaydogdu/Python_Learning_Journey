print(""" 
****************
Toplama Programı
****************
""")

toplam = 0

while True:
    sayı = input("Bir Sayı Giriniz : ")
    if (sayı == "q") :
        print(" Çıkış Yapılıyor")
        break
    toplam += int(sayı)
    print("Toplam : ",toplam)