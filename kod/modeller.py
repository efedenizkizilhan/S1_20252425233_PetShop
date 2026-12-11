class PetShopOgesi:
    def __init__(self, oge_id, ad):
        self._id = oge_id
        self.ad = ad

    @property
    def id(self):
        return self._id

    @property
    def ad(self):
        return self._ad

    @ad.setter
    def ad(self, deger):
        if not deger or not str(deger).strip():
            raise ValueError("Ad alanı boş bırakılamaz.")
        self._ad = str(deger).strip()


class Kategori(PetShopOgesi):
    def __init__(self, kategori_id, ad):
        super().__init__(kategori_id, ad)


class Urun(PetShopOgesi):
    def __init__(self, urun_id, ad, kategori_id, tur_etiketi, stok, fiyat, kategori_adi=""):
        super().__init__(urun_id, ad)
        self.kategori_id = kategori_id
        self.tur_etiketi = tur_etiketi
        self.stok = stok
        self.fiyat = fiyat
        self.kategori_adi = kategori_adi

    @property
    def stok(self):
        return self._stok

    @stok.setter
    def stok(self, deger):
        sayi = int(deger)
        if sayi < 0:
            raise ValueError("Stok negatif olamaz.")
        self._stok = sayi

    @property
    def fiyat(self):
        return self._fiyat

    @fiyat.setter
    def fiyat(self, deger):
        tutar = float(deger)
        if tutar < 0:
            raise ValueError("Fiyat negatif olamaz.")
        self._fiyat = tutar