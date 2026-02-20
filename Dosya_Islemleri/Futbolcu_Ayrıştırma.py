def futbolcu_ayristir():
    gs_listesi = []
    fb_listesi = []
    bjk_listesi = []

    try:
        # 1. Dosyayı okuma modunda açıyoruz
        with open("futbolcular.txt", "r", encoding="UTF-8") as file:
            for satir in file:
                satir = satir.strip()  # Satır sonundaki boşluk ve \n temizlenir
                if not satir:
                    continue

                # Virgül ile isim ve takımı ayırıyoruz
                parcalar = satir.split(",")
                isim = parcalar[0]
                takim = parcalar[1]

                # Takım kontrolü yapıp ilgili listeye ekliyoruz
                if takim == "Galatasaray":
                    gs_listesi.append(satir + "\n")
                elif takim == "Fenerbahçe":
                    fb_listesi.append(satir + "\n")
                elif takim == "Beşiktaş":
                    bjk_listesi.append(satir + "\n")

        # 2. Her listeyi kendi dosyasına yazıyoruz
        with open("gs.txt", "w", encoding="UTF-8") as f_gs:
            f_gs.writelines(gs_listesi)

        with open("fb.txt", "w", encoding="UTF-8") as f_fb:
            f_fb.writelines(fb_listesi)

        with open("bjk.txt", "w", encoding="UTF-8") as f_bjk:
            f_bjk.writelines(bjk_listesi)

        print("İşlem tamam! gs.txt, fb.txt ve bjk.txt dosyaları oluşturuldu.")

    except FileNotFoundError:
        print("Hata: 'futbolcular.txt' dosyası bulunamadı. Lütfen kodla aynı klasörde olduğundan emin olun.")


# Fonksiyonu çalıştıralım
futbolcu_ayristir()