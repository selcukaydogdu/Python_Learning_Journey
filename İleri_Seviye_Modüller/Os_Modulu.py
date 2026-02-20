import os

# Masaüstü yolunu otomatik ve hatasız alır
masaustu_yolu = os.path.join(os.path.expanduser("~"), "Desktop")

# Kayıt dosyalarının yolları
pdf_kayit = os.path.join(masaustu_yolu, "pdf_dosyalari.txt")
mp4_kayit = os.path.join(masaustu_yolu, "mp4_dosyalari.txt")
txt_kayit = os.path.join(masaustu_yolu, "txt_dosyalari.txt")

# Dosyaları yazma modunda ('w') açıyoruz (öncekileri temizler)
with open(pdf_kayit, "w", encoding="utf-8") as f_pdf, \
        open(mp4_kayit, "w", encoding="utf-8") as f_mp4, \
        open(txt_kayit, "w", encoding="utf-8") as f_txt:
    # Tüm alt klasörleri dolaş
    for klasor_yolu, klasor_isimleri, dosya_isimleri in os.walk(masaustu_yolu):
        for dosya in dosya_isimleri:
            tam_yol = os.path.join(klasor_yolu, dosya)

            # Uzantı kontrolü (Küçük harfe çevirerek kontrol etmek daha güvenlidir)
            if dosya.lower().endswith(".pdf"):
                f_pdf.write(f"İsim: {dosya} | Konum: {tam_yol}\n")

            elif dosya.lower().endswith(".mp4"):
                f_mp4.write(f"İsim: {dosya} | Konum: {tam_yol}\n")

            elif dosya.lower().endswith(".txt"):
                # Kayıt dosyalarının kendisini taramaya dahil etmemek için kontrol
                if dosya not in ["pdf_dosyalari.txt", "mp4_dosyalari.txt", "txt_dosyalari.txt"]:
                    f_txt.write(f"İsim: {dosya} | Konum: {tam_yol}\n")

print("İşlem tamamlandı! Masaüstündeki .txt dosyalarını kontrol edebilirsin.")