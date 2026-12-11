import tkinter as tk
from tkinter import ttk, messagebox
from modeller import Urun, Kategori


class PetShopArayuz:
    def __init__(self, root, db):
        self.root = root
        self.db = db
        self.root.title("Pet Shop Stok & Ürün Yönetim Sistemi")
        self.root.geometry("1050x640")
        self.root.configure(bg="#F3F5F9")

        self.renk_sidebar = "#1E293B"
        self.renk_sidebar_aktif = "#334155"
        self.renk_vurgu = "#0D9488"
        self.renk_tehlike = "#E11D48"
        self.renk_uyari = "#D97706"
        self.renk_kart = "#FFFFFF"
        self.renk_yazi = "#1E293B"

        self.secili_urun_id = None
        self.kategori_haritasi = {}

        self._stil_ayarla()
        self._arayuz_olustur()
        self.tablo_yenile()

    def _stil_ayarla(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#FFFFFF", foreground="#1E293B", rowheight=32, font=("Segoe UI", 10))
        style.configure("Treeview.Heading", background="#E2E8F0", foreground="#0F172A", font=("Segoe UI", 10, "bold"))
        style.map("Treeview", background=[("selected", "#CCFBF1")], foreground=[("selected", "#0F172A")])

    def _arayuz_olustur(self):
        sidebar = tk.Frame(self.root, bg=self.renk_sidebar, width=220)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="🐾 PET SHOP\nSTOK PANELİ", bg=self.renk_sidebar, fg="#FFFFFF", font=("Segoe UI", 14, "bold"), pady=28).pack(fill="x")

        self.btn_urunler = tk.Button(sidebar, text="📦  Ürün & Stok İşlemleri", bg=self.renk_sidebar_aktif, fg="#FFFFFF", bd=0, anchor="w", padx=20, pady=12, font=("Segoe UI", 10, "bold"), cursor="hand2", command=lambda: self._sayfa_degistir("urunler"))
        self.btn_urunler.pack(fill="x", pady=4)

        self.btn_kategoriler = tk.Button(sidebar, text="🏷️  Kategori Yönetimi", bg=self.renk_sidebar, fg="#CBD5E1", bd=0, anchor="w", padx=20, pady=12, font=("Segoe UI", 10), cursor="hand2", command=lambda: self._sayfa_degistir("kategoriler"))
        self.btn_kategoriler.pack(fill="x", pady=4)

        tk.Label(sidebar, text="MBP 207 Dönem Projesi\nEfe Deniz Kızılhan", bg=self.renk_sidebar, fg="#64748B", font=("Segoe UI", 8), pady=20).pack(side="bottom")

        self.ana_alan = tk.Frame(self.root, bg="#F3F5F9")
        self.ana_alan.pack(side="right", fill="both", expand=True, padx=24, pady=20)

        self.sayfa_urunler = tk.Frame(self.ana_alan, bg="#F3F5F9")
        self.sayfa_kategoriler = tk.Frame(self.ana_alan, bg="#F3F5F9")

        self._urun_sayfasi_kur()
        self._kategori_sayfasi_kur()
        self._sayfa_degistir("urunler")

    def _sayfa_degistir(self, sayfa):
        self.sayfa_urunler.pack_forget()
        self.sayfa_kategoriler.pack_forget()

        if sayfa == "urunler":
            self.sayfa_urunler.pack(fill="both", expand=True)
            self.btn_urunler.configure(bg=self.renk_sidebar_aktif, fg="#FFFFFF", font=("Segoe UI", 10, "bold"))
            self.btn_kategoriler.configure(bg=self.renk_sidebar, fg="#CBD5E1", font=("Segoe UI", 10))
            self._kategori_combosu_doldur()
        else:
            self.sayfa_kategoriler.pack(fill="both", expand=True)
            self.btn_kategoriler.configure(bg=self.renk_sidebar_aktif, fg="#FFFFFF", font=("Segoe UI", 10, "bold"))
            self.btn_urunler.configure(bg=self.renk_sidebar, fg="#CBD5E1", font=("Segoe UI", 10))
            self._kategori_listesi_yenile()

    def _urun_sayfasi_kur(self):
        ust = tk.Frame(self.sayfa_urunler, bg="#F3F5F9")
        ust.pack(fill="x", pady=(0, 15))

        tk.Label(ust, text="Ürün ve Stok Yönetimi", bg="#F3F5F9", fg=self.renk_yazi, font=("Segoe UI", 18, "bold")).pack(side="left")

        arama_cerceve = tk.Frame(ust, bg="#FFFFFF", padx=10, pady=5, highlightbackground="#CBD5E1", highlightthickness=1)
        arama_cerceve.pack(side="right")
        tk.Label(arama_cerceve, text="🔍", bg="#FFFFFF").pack(side="left")
        self.ent_arama = tk.Entry(arama_cerceve, bd=0, font=("Segoe UI", 10), width=24)
        self.ent_arama.pack(side="left", padx=6)
        self.ent_arama.bind("<KeyRelease>", lambda e: self.tablo_yenile())

        form_kart = tk.Frame(self.sayfa_urunler, bg=self.renk_kart, padx=20, pady=16)
        form_kart.pack(fill="x", pady=(0, 16))

        tk.Label(form_kart, text="Ürün Adı:", bg=self.renk_kart, font=("Segoe UI", 9, "bold")).grid(row=0, column=0, sticky="w")
        self.ent_ad = ttk.Entry(form_kart, width=28, font=("Segoe UI", 10))
        self.ent_ad.grid(row=1, column=0, padx=(0, 15), pady=(4, 10))

        tk.Label(form_kart, text="Kategori:", bg=self.renk_kart, font=("Segoe UI", 9, "bold")).grid(row=0, column=1, sticky="w")
        self.cmb_kategori = ttk.Combobox(form_kart, state="readonly", width=22, font=("Segoe UI", 10))
        self.cmb_kategori.grid(row=1, column=1, padx=(0, 15), pady=(4, 10))

        tk.Label(form_kart, text="Hayvan Türü:", bg=self.renk_kart, font=("Segoe UI", 9, "bold")).grid(row=0, column=2, sticky="w")
        self.cmb_tur = ttk.Combobox(form_kart, values=["Kedi", "Köpek", "Kuş", "Balık", "Sürüngen", "Kemirgen"], state="readonly", width=16, font=("Segoe UI", 10))
        self.cmb_tur.current(0)
        self.cmb_tur.grid(row=1, column=2, padx=(0, 15), pady=(4, 10))

        tk.Label(form_kart, text="Stok Adedi:", bg=self.renk_kart, font=("Segoe UI", 9, "bold")).grid(row=2, column=0, sticky="w")
        self.ent_stok = ttk.Entry(form_kart, width=28, font=("Segoe UI", 10))
        self.ent_stok.grid(row=3, column=0, padx=(0, 15), pady=(4, 5))

        tk.Label(form_kart, text="Birim Fiyat (₺):", bg=self.renk_kart, font=("Segoe UI", 9, "bold")).grid(row=2, column=1, sticky="w")
        self.ent_fiyat = ttk.Entry(form_kart, width=24, font=("Segoe UI", 10))
        self.ent_fiyat.grid(row=3, column=1, padx=(0, 15), pady=(4, 5))

        buton_alani = tk.Frame(form_kart, bg=self.renk_kart)
        buton_alani.grid(row=3, column=2, columnspan=2, sticky="e")

        self._buton_yap(buton_alani, "➕ Ekle", self.renk_vurgu, self.urun_ekle_tiklandi).pack(side="left", padx=4)
        self._buton_yap(buton_alani, "✏️ Güncelle", self.renk_uyari, self.urun_guncelle_tiklandi).pack(side="left", padx=4)
        self._buton_yap(buton_alani, "🗑️ Sil", self.renk_tehlike, self.urun_sil_tiklandi).pack(side="left", padx=4)
        self._buton_yap(buton_alani, "Temizle", "#64748B", self.form_temizle).pack(side="left", padx=4)

        tablo_kart = tk.Frame(self.sayfa_urunler, bg=self.renk_kart, padx=15, pady=15)
        tablo_kart.pack(fill="both", expand=True)

        kolonlar = ("id", "ad", "kategori", "tur", "stok", "fiyat")
        self.tree = ttk.Treeview(tablo_kart, columns=kolonlar, show="headings", selectmode="browse")
        for col, baslik in zip(kolonlar, ["ID", "Ürün Adı", "Kategori", "Hayvan Türü", "Stok", "Fiyat (₺)"]):
            self.tree.heading(col, text=baslik)

        self.tree.column("id", width=50, anchor="center")
        self.tree.column("ad", width=250)
        self.tree.column("kategori", width=150)
        self.tree.column("tur", width=110, anchor="center")
        self.tree.column("stok", width=80, anchor="center")
        self.tree.column("fiyat", width=100, anchor="e")

        scrollbar = ttk.Scrollbar(tablo_kart, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.tree.bind("<<TreeviewSelect>>", self._satir_secildi)

    def _kategori_sayfasi_kur(self):
        tk.Label(self.sayfa_kategoriler, text="Kategori Yönetimi", bg="#F3F5F9", fg=self.renk_yazi, font=("Segoe UI", 18, "bold")).pack(anchor="w", pady=(0, 15))

        kart = tk.Frame(self.sayfa_kategoriler, bg=self.renk_kart, padx=20, pady=20)
        kart.pack(fill="x", pady=(0, 15))

        tk.Label(kart, text="Yeni Kategori Adı:", bg=self.renk_kart, font=("Segoe UI", 10, "bold")).pack(side="left")
        self.ent_yeni_kat = ttk.Entry(kart, width=30, font=("Segoe UI", 10))
        self.ent_yeni_kat.pack(side="left", padx=12)
        self._buton_yap(kart, "➕ Kategori Ekle", self.renk_vurgu, self.kategori_ekle_tiklandi).pack(side="left")

        liste_kart = tk.Frame(self.sayfa_kategoriler, bg=self.renk_kart, padx=20, pady=20)
        liste_kart.pack(fill="both", expand=True)

        self.kat_listbox = tk.Listbox(liste_kart, font=("Segoe UI", 11), bd=0, highlightthickness=1, highlightcolor="#CBD5E1")
        self.kat_listbox.pack(fill="both", expand=True)

    def _buton_yap(self, parent, metin, renk, komut):
        return tk.Button(parent, text=metin, bg=renk, fg="#FFFFFF", bd=0, padx=12, pady=7, font=("Segoe UI", 9, "bold"), cursor="hand2", command=komut)

    def _kategori_combosu_doldur(self):
        kategoriler = self.db.kategorileri_getir()
        self.kategori_haritasi = {k.ad: k.id for k in kategoriler}
        self.cmb_kategori["values"] = list(self.kategori_haritasi.keys())
        if self.cmb_kategori["values"]:
            self.cmb_kategori.current(0)

    def _kategori_listesi_yenile(self):
        self.kat_listbox.delete(0, tk.END)
        for k in self.db.kategorileri_getir():
            self.kat_listbox.insert(tk.END, f"  #{k.id}  -  {k.ad}")

    def tablo_yenile(self):
        self._kategori_combosu_doldur()
        for item in self.tree.get_children():
            self.tree.delete(item)
        aranan = self.ent_arama.get().strip().lower()
        for u in self.db.urunleri_getir():
            if not aranan or aranan in u.ad.lower() or aranan in u.kategori_adi.lower():
                self.tree.insert("", tk.END, values=(u.id, u.ad, u.kategori_adi, u.tur_etiketi, u.stok, f"{u.fiyat:.2f}"))

    def _satir_secildi(self, event):
        secim = self.tree.selection()
        if not secim:
            return
        d = self.tree.item(secim[0], "values")
        self.secili_urun_id = int(d[0])
        self.ent_ad.delete(0, tk.END)
        self.ent_ad.insert(0, d[1])
        self.cmb_kategori.set(d[2])
        self.cmb_tur.set(d[3])
        self.ent_stok.delete(0, tk.END)
        self.ent_stok.insert(0, d[4])
        self.ent_fiyat.delete(0, tk.END)
        self.ent_fiyat.insert(0, d[5])

    def form_temizle(self):
        self.secili_urun_id = None
        self.ent_ad.delete(0, tk.END)
        self.ent_stok.delete(0, tk.END)
        self.ent_fiyat.delete(0, tk.END)

    def urun_ekle_tiklandi(self):
        try:
            ad = self.ent_ad.get().strip()
            kat_id = self.kategori_haritasi.get(self.cmb_kategori.get())
            tur = self.cmb_tur.get()
            stok = int(self.ent_stok.get())
            fiyat = float(self.ent_fiyat.get())
            yeni_urun = Urun(None, ad, kat_id, tur, stok, fiyat)
            self.db.urun_ekle(yeni_urun)
            self.tablo_yenile()
            self.form_temizle()
            messagebox.showinfo("Başarılı", "Ürün stoğa eklendi.")
        except ValueError as hata:
            messagebox.showerror("Giriş Hatası", str(hata))
        except Exception as e:
            messagebox.showerror("Hata", str(e))

    def urun_guncelle_tiklandi(self):
        if not self.secili_urun_id:
            messagebox.showwarning("Uyarı", "Lütfen tablodan bir ürün seçin.")
            return
        try:
            ad = self.ent_ad.get().strip()
            kat_id = self.kategori_haritasi.get(self.cmb_kategori.get())
            tur = self.cmb_tur.get()
            stok = int(self.ent_stok.get())
            fiyat = float(self.ent_fiyat.get())
            guncel_urun = Urun(self.secili_urun_id, ad, kat_id, tur, stok, fiyat)
            self.db.urun_guncelle(guncel_urun)
            self.tablo_yenile()
            self.form_temizle()
            messagebox.showinfo("Başarılı", "Ürün güncellendi.")
        except ValueError as hata:
            messagebox.showerror("Giriş Hatası", str(hata))
        except Exception as e:
            messagebox.showerror("Hata", str(e))

    def urun_sil_tiklandi(self):
        if not self.secili_urun_id:
            messagebox.showwarning("Uyarı", "Lütfen silinecek ürünü seçin.")
            return
        if messagebox.askyesno("Onay", "Seçili ürünü silmek istiyor musunuz?"):
            self.db.urun_sil(self.secili_urun_id)
            self.tablo_yenile()
            self.form_temizle()

    def kategori_ekle_tiklandi(self):
        ad = self.ent_yeni_kat.get().strip()
        try:
            yeni_kat = Kategori(None, ad)
            self.db.kategori_ekle(yeni_kat)
            self.ent_yeni_kat.delete(0, tk.END)
            self._kategori_listesi_yenile()
            messagebox.showinfo("Başarılı", "Kategori eklendi.")
        except ValueError as hata:
            messagebox.showerror("Giriş Hatası", str(hata))
        except Exception as e:
            messagebox.showerror("Hata", str(e))