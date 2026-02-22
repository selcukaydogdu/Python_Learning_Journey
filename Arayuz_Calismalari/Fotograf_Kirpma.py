import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageFilter, ImageTk


class FotoEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Görsel Düzenleyici v1.2 (Kırpma Destekli)")
        self.root.geometry("900x700")

        # Değişkenler
        self.orijinal_resim = None  # İşlemler için
        self.tk_resim = None  # Ekranda göstermek için
        self.start_x = None
        self.start_y = None
        self.rect = None

        # --- Arayüz ---
        self.canvas = tk.Canvas(root, bg="gray", cursor="cross")
        self.canvas.pack(fill="both", expand=True, padx=10, pady=10)

        # Fare Olayları (Kırpma için)
        self.canvas.bind("<ButtonPress-1>", self.on_button_press)
        self.canvas.bind("<B1-Motion>", self.on_move_press)
        self.canvas.bind("<ButtonRelease-1>", self.on_button_release)

        buton_paneli = tk.Frame(root)
        buton_paneli.pack(pady=10)

        tk.Button(buton_paneli, text="Fotoğraf Seç", command=self.dosya_sec).grid(row=0, column=0, padx=5)
        tk.Button(buton_paneli, text="180° Döndür", command=self.dondur).grid(row=0, column=1, padx=5)
        tk.Button(buton_paneli, text="Siyah Beyaz", command=self.gri_yap).grid(row=0, column=2, padx=5)
        tk.Button(buton_paneli, text="Kırp", command=self.kirp, bg="orange").grid(row=0, column=3, padx=5)
        tk.Button(buton_paneli, text="Kaydet", command=self.kaydet, bg="green", fg="green").grid(row=0, column=4,
                                                                                                 padx=5)

    def dosya_sec(self):
        yol = filedialog.askopenfilename()
        if yol:
            self.orijinal_resim = Image.open(yol)
            self.goster()

    def goster(self):
        if self.orijinal_resim:
            # Ekrana sığdırma (en-boy oranını koruyarak)
            genislik, yukseklik = self.orijinal_resim.size
            oran = min(800 / genislik, 500 / yukseklik)
            yeni_boyut = (int(genislik * oran), int(yukseklik * oran))

            self.ekran_resmi = self.orijinal_resim.resize(yeni_boyut, Image.LANCZOS)
            self.tk_resim = ImageTk.PhotoImage(self.ekran_resmi)

            self.canvas.config(width=yeni_boyut[0], height=yeni_boyut[1])
            self.canvas.create_image(0, 0, anchor="nw", image=self.tk_resim)

    # --- Kırpma Mantığı ---
    def on_button_press(self, event):
        self.start_x = event.x
        self.start_y = event.y
        self.rect = self.canvas.create_rectangle(self.start_x, self.start_y, 1, 1, outline='red', width=2)

    def on_move_press(self, event):
        cur_x, cur_y = (event.x, event.y)
        self.canvas.coords(self.rect, self.start_x, self.start_y, cur_x, cur_y)

    def on_button_release(self, event):
        self.end_x, self.end_y = (event.x, event.y)

    def kirp(self):
        if self.orijinal_resim and self.start_x is not None:
            # Ekrandaki koordinatları gerçek resim boyutuna çevirme
            genislik, yukseklik = self.orijinal_resim.size
            e_gen, e_yuk = self.ekran_resmi.size

            oran_x = genislik / e_gen
            oran_y = yukseklik / e_yuk

            sol = min(self.start_x, self.end_x) * oran_x
            ust = min(self.start_y, self.end_y) * oran_y
            sag = max(self.start_x, self.end_x) * oran_x
            alt = max(self.start_y, self.end_y) * oran_y

            self.orijinal_resim = self.orijinal_resim.crop((sol, ust, sag, alt))
            self.goster()
            messagebox.showinfo("Bilgi", "Seçili alan kırpıldı!")

    def dondur(self):
        if self.orijinal_resim:
            self.orijinal_resim = self.orijinal_resim.rotate(180, expand=True)
            self.goster()

    def gri_yap(self):
        if self.orijinal_resim:
            self.orijinal_resim = self.orijinal_resim.convert("L")
            self.goster()

    def kaydet(self):
        if self.orijinal_resim:
            yol = filedialog.asksaveasfilename(defaultextension=".jpg")
            if yol:
                self.orijinal_resim.save(yol)
                messagebox.showinfo("Başarılı", "Kaydedildi!")


if __name__ == "__main__":
    root = tk.Tk()
    app = FotoEditor(root)
    root.mainloop()