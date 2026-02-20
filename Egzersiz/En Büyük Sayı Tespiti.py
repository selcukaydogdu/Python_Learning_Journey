print(""" 
****************
En Büyük Sayı Tespiti
****************
""")
a = int(input("Birinci Sayıyı Giriniz :"))
b = int(input("İkinci Sayıyı Giriniz :"))
c = int(input("Üçüncü Sayıyı Giriniz :"))

if (a > b and a > c):
    print("En bÜyük Sayı :", a)
elif (b > a and b > c):
    print("En bÜyük Sayı :", b)
elif (c > a and c >b):
    print("En bÜyük Sayı :", c)