print(""" 
****************
Sadece 3'e Bölünen Sayılar Programı
****************
""")

i = 0

while (i < 101):

    if (i % 3 != 0):
        i += 1
        continue

    print("i:", i)
    i += 1