import sqlite3

# Veritabanı bağlantısı
con = sqlite3.connect("market_envanter.db")
cursor = con.cursor()
con.commit()
con.close()