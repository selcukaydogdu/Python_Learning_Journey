import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
import tkinter as tk
from tkinter import messagebox, filedialog

# Seçilen dosyanın yolunu saklamak için global değişken
dosya_yolu = ""


def dosya_sec():
    global dosya_yolu
    dosya_yolu = filedialog.askopenfilename()
    if dosya_yolu:
        lbl_dosya_durumu.config(text=f"Seçilen Dosya: {os.path.basename(dosya_yolu)}", fg="blue")


def mail_gonder():
    alici = entry_alici.get()
    konu = entry_konu.get()
    mesaj_metni = text_mesaj.get("1.0", tk.END)

    sifre = os.getenv("GMAIL_SIFRE")
    gonderen_mail = "selcukay87@gmail.com"

    if not sifre:
        messagebox.showerror("Hata", "GMAIL_SIFRE çevre değişkeni bulunamadı!")
        return

    mesaj = MIMEMultipart()
    mesaj["From"] = gonderen_mail
    mesaj["To"] = alici
    mesaj["Subject"] = konu
    mesaj.attach(MIMEText(mesaj_metni, "plain"))

    # --- Dosya Ekleme Bölümü ---
    if dosya_yolu:
        try:
            with open(dosya_yolu, "rb") as ek:
                payload = MIMEBase("application", "octet-stream")
                payload.set_payload(ek.read())
                encoders.encode_base64(payload)
                payload.add_header(
                    "Content-Disposition",
                    f"attachment; filename={os.path.basename(dosya_yolu)}",
                )
                mesaj.attach(payload)
        except Exception as e:
            messagebox.showerror("Hata", f"Dosya eklenirken hata oluştu: {e}")
            return

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.ehlo()
        server.starttls()
        server.login(gonderen_mail, sifre)
        server.sendmail(gonderen_mail, alici, mesaj.as_string())
        server.close()
        messagebox.showinfo("Başarılı", "Mail ve dosya başarıyla gönderildi!")
    except Exception as e:
        messagebox.showerror("Hata", f"Gönderim hatası: {e}")


# --- Arayüz Tasarımı ---
root = tk.Tk()
root.title("Gelişmiş Python Mail Gönderici")
root.geometry("450x550")

# Alıcı, Konu ve Mesaj Alanları (Öncekiyle aynı)
tk.Label(root, text="Alıcı Mail:", font=("Arial", 10, "bold")).pack(pady=5)
entry_alici = tk.Entry(root, width=50)
entry_alici.pack(pady=5)

tk.Label(root, text="Konu:", font=("Arial", 10, "bold")).pack(pady=5)
entry_konu = tk.Entry(root, width=50)
entry_konu.pack(pady=5)

tk.Label(root, text="Mesajınız:", font=("Arial", 10, "bold")).pack(pady=5)
text_mesaj = tk.Text(root, width=50, height=8)
text_mesaj.pack(pady=5)

# Dosya Seçme Bölümü
btn_dosya = tk.Button(root, text="📎 Dosya Ekle", command=dosya_sec, bg="#eee")
btn_dosya.pack(pady=5)

lbl_dosya_durumu = tk.Label(root, text="Henüz dosya seçilmedi", font=("Arial", 8, "italic"))
lbl_dosya_durumu.pack(pady=5)

# Gönder Butonu
btn_gonder = tk.Button(root, text="🚀 Mail Gönder", command=mail_gonder,
                       bg="#4CAF50", fg="white", font=("Arial", 11, "bold"), width=20)
btn_gonder.pack(pady=20)

root.mainloop()