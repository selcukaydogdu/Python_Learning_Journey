

import random
import time

print(""" 
****************

Modül Kullanarak Sayı Tahmini Oyunu

1 ile 40* arasında bir sayı tahmin edin.

****************
""")

rastgele_sayı = random.randint(1, 40)
tahmin_hakkı = 7
while True:
    tahmin = int(input(" Tahmininiz :"))

    if (tahmin < rastgele_sayı) :
        print ("Bilgiler Sorgulanıyor")
        time.sleep(1)
        print("Daha yüksek bir tahminde bulunun")
        tahmin_hakkı -= 1
    elif (tahmin > rastgele_sayı) :
        print("Bilgiler Sorgulanıyor")
        time.sleep(1)
        print("Daha Düşük bir tahminde bulunun")
        tahmin_hakkı -= 1
    else :
        print("Bilgiler Sorgulanıyor")
        time.sleep(1)
        print("Tebrikler doğru tahmin ettiniz")
        break
    if (tahmin_hakkı==0):
        print("Tahmin Hakkınız Bitmiştir")
        print("Sayımız :", rastgele_sayı)
        break




