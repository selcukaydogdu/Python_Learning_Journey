import requests
import sys

# Ücretsiz bir API anahtarı almanız gerekir (fixer.io veya alternatifleri)
# Örnek olarak ücretsiz ve anahtar istemeyen bir alternatif:
url = "https://api.exchangerate-api.com/v4/latest/"

birinci_doviz = input("Birinci Döviz (Örn: USD): ").upper()
ikinci_doviz = input("İkinci Döviz (Örn: TRY): ").upper()

try:
    miktar = float(input("Miktar: "))
except ValueError:
    sys.stderr.write("Lütfen geçerli bir sayı girin.\n")
    sys.exit()

response = requests.get(url + birinci_doviz)

# Bağlantı kontrolü
if response.status_code != 200:
    sys.stderr.write("API'ye ulaşılamadı. Döviz kodunu kontrol edin.\n")
    sys.exit()

json_verisi = response.json()

try:
    kur = json_verisi["rates"][ikinci_doviz]
    sonuc = kur * miktar
    print(f"{miktar} {birinci_doviz} = {sonuc:.2f} {ikinci_doviz}")
except KeyError:
    sys.stderr.write("Geçersiz döviz birimi girdiniz.\n")