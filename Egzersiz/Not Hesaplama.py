print(""" 
****************
Not Hesaplama Endeksi
****************
""")

vize1 = int(input("Birinci Vize Notu :"))
vize2 = int(input("İkinci Vize Notu :"))
final = int(input("Final Notu :"))

Toplam_Not = vize1*0.3 + vize2*0.3 + final*0.4
if(Toplam_Not >= 90):
    print("Notunuz AA")
elif(Toplam_Not >= 85):
    print("Notunuz BA")
elif(Toplam_Not >= 80):
    print("Notunuz BB")
elif(Toplam_Not >= 75):
    print("Notunuz CB")
elif(Toplam_Not >= 70):
    print("Notunuz CC")
elif(Toplam_Not >= 65):
    print("Notunuz DC")
elif(Toplam_Not >= 60):
    print("Notunuz DD")
elif(Toplam_Not >= 55):
    print("Notunuz FD")
elif(Toplam_Not < 55):
    print("Notunuz FF")