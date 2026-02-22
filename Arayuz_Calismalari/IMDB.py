import time
import tkinter as tk
from tkinter import ttk, messagebox
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


def filmleri_getir():
    for i in tree.get_children():
        tree.delete(i)

    try:
        limit_rating = float(entry_rating.get())
    except ValueError:
        messagebox.showerror("Hata", "Lütfen geçerli bir sayı giriniz.")
        return

    # Tarayıcı Ayarları - GİZLİ MOD
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Tarayıcıyı gizler
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    # IMDb'nin bot olduğunu anlamaması için gerçek bir kullanıcı gibi davranalım
    chrome_options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

    try:
        # Butonu geçici olarak devre dışı bırakalım ki üst üste basılmasın
        btn_ara.config(state="disabled", text="Taranıyor...")
        root.update()

        driver = webdriver.Chrome(options=chrome_options)
        driver.get("https://www.imdb.com/chart/top/")

        # Sayfayı yavaşça aşağı kaydır (Tüm liste için şart)
        for _ in range(5):
            driver.execute_script("window.scrollBy(0, 2000);")
            time.sleep(1)

        filmler = driver.find_elements(By.CSS_SELECTOR, "li.ipc-metadata-list-summary-item")

        bulunan_count = 0
        for film in filmler:
            try:
                baslik_el = film.find_element(By.CSS_SELECTOR, "h3.ipc-title__text")
                rating_el = film.find_element(By.CSS_SELECTOR, "span.ipc-rating-star--rating")

                b_text = baslik_el.text.split(' ', 1)[1] if '.' in baslik_el.text[:4] else baslik_el.text
                r_val = float(rating_el.text.split()[0])

                if r_val >= limit_rating:
                    tree.insert("", "end", values=(b_text, r_val))
                    bulunan_count += 1
            except:
                continue

        driver.quit()
        btn_ara.config(state="normal", text="TAM TARAMA BAŞLAT")

        if bulunan_count == 0:
            messagebox.showinfo("Sonuç", "Kriterlere uygun film bulunamadı.")
        else:
            root.title(f"IMDb Filtreleyici - {bulunan_count} Film Listelendi")

    except Exception as e:
        btn_ara.config(state="normal", text="TAM TARAMA BAŞLAT")
        messagebox.showerror("Hata", f"İşlem sırasında bir sorun oluştu: {str(e)}")


# --- Arayüz ---
root = tk.Tk()
root.title("IMDb Selenium (Arka Plan Modu)")
root.geometry("650x600")

frame = tk.Frame(root, pady=15)
frame.pack()

tk.Label(frame, text="Min. Rating:", font=("Arial", 10, "bold")).pack(side="left", padx=5)
entry_rating = tk.Entry(frame, width=8, font=("Arial", 10))
entry_rating.insert(0, "8.0")
entry_rating.pack(side="left", padx=5)

btn_ara = tk.Button(frame, text="TAM TARAMA BAŞLAT", command=filmleri_getir,
                    bg="#f5c518", fg="black", font=("Arial", 9, "bold"), padx=15)
btn_ara.pack(side="left", padx=10)

tree = ttk.Treeview(root, columns=("F", "R"), show="headings")
tree.heading("F", text="Film Adı");
tree.heading("R", text="Puan")
tree.column("F", width=500);
tree.column("R", width=80, anchor="center")

sb = ttk.Scrollbar(root, command=tree.yview);
tree.configure(yscroll=sb.set)
sb.pack(side="right", fill="y");
tree.pack(expand=True, fill="both", padx=10, pady=10)

root.mainloop()