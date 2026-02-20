with open("mail.txt", "r", encoding="utf-8") as file:
    for satir in file:
        # Satırın başındaki ve sonundaki boşlukları temizleyelim
        mail = satir.strip()

        # 1. Şart: İçinde "@" geçiyor mu? (find metodu bulunamazsa -1 döner)
        # 2. Şart: ".com" ile mi bitiyor?
        if mail.find("@") != -1 and mail.endswith(".com"):
            print(mail)