print(""" 
****************
Mükemmel Sayı Bulma Programı
****************
""")

i = 1
toplam = 0

sayı = int(input("Sayı Giriniz :"))
for i in range(1,sayı) :
    if (sayı % i == 0):
        toplam += i
if (toplam == sayı) :
    print("Girdiğiniz sayı mükemmel bir sayıdır")
else :
    print ("Girilen sayı mükemmel sayı değildir")