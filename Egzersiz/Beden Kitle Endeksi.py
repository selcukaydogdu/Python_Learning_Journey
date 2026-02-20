print(""" 
****************
Beden Kitle Endeksi
****************
""")
Boy =float(input("Boyunuzu Giriniz :"))
Kilo = int(input("Kilonuzu Giriniz :"))
bki = Kilo / (Boy * Boy)
print("Beden Kitle İndeksi {} ".format(bki))

if(bki< 18.5 ):
    print("Zayıf")
elif(bki>=18.5 and bki<25):
    print("Normal")
elif(bki>=25 and bki<30):
    print("Fazla Kilolu")
elif(bki>=30):
    print("Obez")