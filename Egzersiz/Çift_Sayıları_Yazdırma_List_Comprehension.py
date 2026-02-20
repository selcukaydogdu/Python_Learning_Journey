print(""" 
****************
List Comprehension ile Çift Sayıları Yazdırma
****************
""")

liste = list(range(1,101))
liste2 = [i for i in liste if (i % 2 == 0)]
print(liste2)
