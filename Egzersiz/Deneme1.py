import Modulu1

def menu():
    print("""
    --- Bilimsel Hesap Makinesi ---
    1. Toplama (+)          2. Çıkarma (-)
    3. Çarpma (*)           4. Bölme (/)
    5. Üs Alma (x^y)        6. Karekök Bulma (√x)
    7. Faktöriyel (n!)      8. Logaritma (log x)
    9. Sinüs (sin x)        10. Kosinüs (cos x)
    0. Çıkış
    -------------------------------
    """)


def hesap_makinesi():
    while True:
        menu()
        secim = input("Yapmak istediğiniz işlemi seçin (0-10): ")

        if secim == '0':
            print("Programdan çıkılıyor... Hoşça kalın!")
            break

        try:
            # Tek sayı gerektiren işlemler (6, 7, 8, 9, 10)
            if secim in ['6', '7', '8', '9', '10']:
                sayi = float(input("Sayıyı giriniz: "))

                if secim == '6':
                    print(f"Sonuç: √{sayi} = {Modulu1.sqrt(sayi)}")
                elif secim == '7':
                    print(f"Sonuç: {int(sayi)}! = {Modulu1.factorial(int(sayi))}")
                elif secim == '8':
                    taban = input("Logaritma tabanı (Varsayılan e, 10 için 10 yazın): ")
                    if taban == "" or taban == "e":
                        print(f"Sonuç: ln({sayi}) = {Modulu1.log(sayi)}")
                    else:
                        print(f"Sonuç: log{taban}({sayi}) = {Modulu1.log(sayi, float(taban))}")
                elif secim == '9':
                    # math.sin radyan bekler, math.radians ile dereceye çeviriyoruz
                    radyan = Modulu1.radians(sayi)
                    print(f"Sonuç: sin({sayi}°) = {Modulu1.sin(radyan)}")
                elif secim == '10':
                    radyan = Modulu1.radians(sayi)
                    print(f"Sonuç: cos({sayi}°) = {Modulu1.cos(radyan)}")

            # İki sayı gerektiren işlemler (1, 2, 3, 4, 5)
            elif secim in ['1', '2', '3', '4', '5']:
                s1 = float(input("1. Sayıyı giriniz: "))
                s2 = float(input("2. Sayıyı giriniz: "))

                if secim == '1':
                    print(f"Sonuç: {s1} + {s2} = {s1 + s2}")
                elif secim == '2':
                    print(f"Sonuç: {s1} - {s2} = {s1 - s2}")
                elif secim == '3':
                    print(f"Sonuç: {s1} * {s2} = {s1 * s2}")
                elif secim == '4':
                    if s2 == 0:
                        print("Hata: Bir sayı sıfıra bölünemez!")
                    else:
                        print(f"Sonuç: {s1} / {s2} = {s1 / s2}")
                elif secim == '5':
                    print(f"Sonuç: {s1}^{s2} = {Modulu1.pow(s1, s2)}")

            else:
                print("Geçersiz seçim! Lütfen 0-10 arası bir rakam girin.")

        except ValueError as e:
            print(f"Hata: Geçersiz değer girdiniz! ({e})")
        except Exception as e:
            print(f"Bir hata oluştu: {e}")

        input("\nDevam etmek için Enter'a basın...")


# Programı başlat
if __name__ == "__main__":
    hesap_makinesi()