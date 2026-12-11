import sqlite3
from modeller import Kategori, Urun


class VeriTabani:
    def __init__(self, db_adi="petshop.db"):
        self.db_adi = db_adi
        self.baglanti = sqlite3.connect(self.db_adi)
        self.baglanti.execute("PRAGMA foreign_keys = ON;")
        self.tablolari_olustur()

    def tablolari_olustur(self):
        imlec = self.baglanti.cursor()
        imlec.execute("""
            CREATE TABLE IF NOT EXISTS kategoriler (
                kategori_id INTEGER PRIMARY KEY AUTOINCREMENT,
                kategori_adi TEXT NOT NULL UNIQUE
            )
        """)
        imlec.execute("""
            CREATE TABLE IF NOT EXISTS urunler (
                urun_id INTEGER PRIMARY KEY AUTOINCREMENT,
                urun_adi TEXT NOT NULL,
                kategori_id INTEGER NOT NULL,
                tur_etiketi TEXT NOT NULL,
                stok_miktari INTEGER NOT NULL,
                birim_fiyat REAL NOT NULL,
                FOREIGN KEY (kategori_id) REFERENCES kategoriler(kategori_id)
            )
        """)
        imlec.execute("SELECT COUNT(*) FROM kategoriler")
        if imlec.fetchone()[0] == 0:
            imlec.executemany(
                "INSERT INTO kategoriler (kategori_adi) VALUES (?)",
                [("Kuru Mama",), ("Aksesuar & Tasma",), ("Bakım & Sağlık",), ("Oyuncak",)]
            )
        self.baglanti.commit()

    def kategorileri_getir(self):
        imlec = self.baglanti.cursor()
        imlec.execute("SELECT kategori_id, kategori_adi FROM kategoriler ORDER BY kategori_adi")
        return [Kategori(satir[0], satir[1]) for satir in imlec.fetchall()]

    def kategori_ekle(self, kategori):
        imlec = self.baglanti.cursor()
        imlec.execute("INSERT INTO kategoriler (kategori_adi) VALUES (?)", (kategori.ad,))
        self.baglanti.commit()

    def urunleri_getir(self):
        imlec = self.baglanti.cursor()
        imlec.execute("""
            SELECT u.urun_id, u.urun_adi, u.kategori_id, u.tur_etiketi, u.stok_miktari, u.birim_fiyat, k.kategori_adi
            FROM urunler u
            JOIN kategoriler k ON u.kategori_id = k.kategori_id
            ORDER BY u.urun_id DESC
        """)
        return [Urun(s[0], s[1], s[2], s[3], s[4], s[5], s[6]) for s in imlec.fetchall()]

    def urun_ekle(self, urun):
        imlec = self.baglanti.cursor()
        imlec.execute(
            "INSERT INTO urunler (urun_adi, kategori_id, tur_etiketi, stok_miktari, birim_fiyat) VALUES (?, ?, ?, ?, ?)",
            (urun.ad, urun.kategori_id, urun.tur_etiketi, urun.stok, urun.fiyat)
        )
        self.baglanti.commit()

    def urun_guncelle(self, urun):
        imlec = self.baglanti.cursor()
        imlec.execute(
            "UPDATE urunler SET urun_adi=?, kategori_id=?, tur_etiketi=?, stok_miktari=?, birim_fiyat=? WHERE urun_id=?",
            (urun.ad, urun.kategori_id, urun.tur_etiketi, urun.stok, urun.fiyat, urun.id)
        )
        self.baglanti.commit()

    def urun_sil(self, urun_id):
        imlec = self.baglanti.cursor()
        imlec.execute("DELETE FROM urunler WHERE urun_id=?", (urun_id,))
        self.baglanti.commit()