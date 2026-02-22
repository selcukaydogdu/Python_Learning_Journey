import tkinter as tk
from tkinter import messagebox
import requests


def donustur():
    try:
        ana_doviz = entry_birinci.get().upper()
        hedef_doviz = entry_ikinci.get().upper()
        miktar_str = entry_miktar.get()

        if not miktar_str:
            messagebox.showwarning("Uyarı", "Lütfen bir miktar girin!")
            return

        miktar = float(miktar_str)

        url = f"https://api.exchangerate-api.com/v4/latest/{ana_doviz}"
        response = requests.get(url)
        veriler = response.json()

        if "rates" in veriler:
            kur = veriler["rates"][hedef_doviz]
            sonuc = kur * miktar
            # Sonucu turkuaz ve belirgin yapıyoruz
            label_sonuc.config(text=f"{miktar} {ana_doviz} = {sonuc:.2f} {hedef_doviz}", fg="#00CED1")
        else:
            messagebox.showerror("Hata", "Döviz kodu bulunamadı!")

    except Exception as e:
        messagebox.showerror("Hata", "Bir hata oluştu! Döviz kodlarını kontrol edin.")


# Ana Pencere
pencere = tk.Tk()
pencere.title("Döviz Çevirici")
pencere.geometry("350x450")
pencere.configure(bg="#1a1a1a")  # Arka planı koyu yaparak turkuazın parlamasını sağladık

# Stil Ayarları (Turkuaz Tonu: #00CED1)
turkuaz = "#00CED1"
koyu_gri = "#1a1a1a"
beyaz = "#ffffff"

# Arayüz Elemanları
tk.Label(pencere, text="DÖVİZ ÇEVİRİCİ", font=("Arial", 18, "bold"), bg=koyu_gri, fg=turkuaz, pady=20).pack()

tk.Label(pencere, text="Eldeki Döviz (USD, TRY...):", bg=koyu_gri, fg=beyaz).pack(pady=5)
entry_birinci = tk.Entry(pencere, justify='center', font=("Arial", 12))
entry_birinci.pack()

tk.Label(pencere, text="Hedef Döviz (EUR, TRY...):", bg=koyu_gri, fg=beyaz).pack(pady=5)
entry_ikinci = tk.Entry(pencere, justify='center', font=("Arial", 12))
entry_ikinci.pack()

tk.Label(pencere, text="Miktar:", bg=koyu_gri, fg=beyaz).pack(pady=5)
entry_miktar = tk.Entry(pencere, justify='center', font=("Arial", 12))
entry_miktar.pack()

# Buton tasarımı
btn_hesapla = tk.Button(pencere, text="HESAPLA", command=donustur, bg=turkuaz, fg=koyu_gri,
                        font=("Arial", 12, "bold"), width=15, cursor="hand2")
btn_hesapla.pack(pady=30)

label_sonuc = tk.Label(pencere, text="", font=("Arial", 14, "bold"), bg=koyu_gri, fg=turkuaz)
label_sonuc.pack(pady=10)

pencere.mainloop()