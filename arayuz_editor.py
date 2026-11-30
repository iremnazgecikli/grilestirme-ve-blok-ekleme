import tkinter as tk
from tkinter import filedialog, messagebox
import cv2
import numpy as np
import openpyxl
import random


class GoruntuEditorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Görüntü İşleme Proje Editörü")
        self.root.geometry("480x850")

        self.root.attributes('-topmost', True)

        self.secilen_dosya_yolu = None
        self.orijinal_resim = None

        self.lbl_bilgi = tk.Label(
            root,
            text="Lütfen önce Görüntü Oku butonuna basın",
            fg="#d32f2f",
            font=("Arial", 10, "bold")
        )
        self.lbl_bilgi.pack(pady=8)

        # --- ANA BUTONLAR ---
        self.btn_oku = tk.Button(
            root, text="1. Görüntü Oku (Renkli / Seç)",
            command=self.goruntu_oku,
            bg="#0a4919", fg="#fef08a", font=("Arial", 10, "bold"), relief="raised", bd=2
        )
        self.btn_oku.pack(pady=3, fill="x", padx=30)

        self.btn_gri = tk.Button(
            root, text="2. Griye Dönüştür",
            command=self.griye_cevir,
            bg="#1b2c63", fg="#7dd3fc", font=("Arial", 10, "bold"), relief="raised", bd=2
        )
        self.btn_gri.pack(pady=3, fill="x", padx=30)

        self.btn_blok = tk.Button(
            root, text="3. Sol Üst & Sağ Alt 10x10 Blok",
            command=self.blok_ekle,
            bg="#304870", fg="#bbf7d0", font=("Arial", 10, "bold"), relief="raised", bd=2
        )
        self.btn_blok.pack(pady=3, fill="x", padx=30)

        self.btn_dpi = tk.Button(
            root, text="4. DPI / Çözünürlüğü Yarıya Düşür",
            command=self.dpi_dusur,
            bg="#bc1220", fg="#fde047", font=("Arial", 10, "bold"), relief="raised", bd=2
        )
        self.btn_dpi.pack(pady=3, fill="x", padx=30)

        self.btn_lsb = tk.Button(
            root, text="5. En Anlamsız Biti Çıkar ve Farkı Göster",
            command=self.anlamsiz_biti_cikar,
            bg="#371f64", fg="#f9a8d4", font=("Arial", 10, "bold"), relief="raised", bd=2
        )
        self.btn_lsb.pack(pady=3, fill="x", padx=30)

        # --- BİT DERİNLİĞİ ETİKETİ VE YAN YANA 4 BUTON ---
        self.lbl_bit = tk.Label(
            root, text="Gri Seviye (Bit) Dönüşümleri",
            fg="#333333", font=("Arial", 9, "bold")
        )
        self.lbl_bit.pack(pady=(6, 2))

        frame_bit = tk.Frame(root)
        frame_bit.pack(pady=3)

        self.btn_256 = tk.Button(
            frame_bit, text="256 Bit", command=lambda: self.bit_donustur(256),
            bg="#6e1f73", fg="#fde047", font=("Arial", 9, "bold"), width=8
        )
        self.btn_256.pack(side="left", padx=4)

        self.btn_64 = tk.Button(
            frame_bit, text="64 Bit", command=lambda: self.bit_donustur(64),
            bg="#164dbc", fg="#fef08a", font=("Arial", 9, "bold"), width=8
        )
        self.btn_64.pack(side="left", padx=4)

        self.btn_16 = tk.Button(
            frame_bit, text="16 Bit", command=lambda: self.bit_donustur(16),
            bg="#216734", fg="#bbf7d0", font=("Arial", 9, "bold"), width=8
        )
        self.btn_16.pack(side="left", padx=4)

        self.btn_2 = tk.Button(
            frame_bit, text="2 Bit", command=lambda: self.bit_donustur(2),
            bg="#2D4834", fg="#38bdf8", font=("Arial", 9, "bold"), width=8
        )
        self.btn_2.pack(side="left", padx=4)

        # --- DİĞER İŞLEM BUTONLARI ---
        self.btn_laplace = tk.Button(
            self.root, text="Laplace İşlemi",
            command=self.laplace_islemi,
            bg="#262673", fg="#67e8f9", font=("Arial", 10, "bold")
        )
        self.btn_laplace.pack(pady=3, fill="x", padx=30)

        self.btn_negatif = tk.Button(
            self.root, text="Görüntü Negatifi",
            command=self.goruntu_negatifi,
            bg="#0284c7", fg="#fef08a", font=("Arial", 10, "bold")
        )
        self.btn_negatif.pack(pady=3, fill="x", padx=30)

        self.btn_gama = tk.Button(
            self.root, text="Gama Dönüşümü",
            command=self.gama_donusumu,
            bg="#8b5cf6", fg="#fde047", font=("Arial", 10, "bold")
        )
        self.btn_gama.pack(pady=3, fill="x", padx=30)

        self.btn_tuz_biber = tk.Button(
            self.root, text="Tuz & Biber Gürültüsü",
            command=self.tuz_biber_gurultusu,
            bg="#f59e0b", fg="#1e1b4b", font=("Arial", 10, "bold")
        )
        self.btn_tuz_biber.pack(pady=3, fill="x", padx=30)

        # --- YENİ İSTENEN 1-7 MADDELER BUTONLARI ---
        self.lbl_yeni = tk.Label(
            root, text="Kanal, Excel, Rastgele Piksel, HSV ve Renklendirme",
            fg="#1e3a8a", font=("Arial", 9, "bold")
        )
        self.lbl_yeni.pack(pady=(8, 2))

        self.btn_analiz_excel = tk.Button(
            self.root,
            text="A. Gri/Renkli Boyut-Kanal, Rastgele Piksel & Excel",
            command=self.analiz_et_ve_excel_aktar,
            bg="#41167d", fg="#fef08a", font=("Arial", 9, "bold")
        )
        self.btn_analiz_excel.pack(pady=3, fill="x", padx=30)

        self.btn_rgb_kanallar = tk.Button(
            self.root,
            text="B. Orijinal + R, G, B (Gri Tonlu) Kanallar",
            command=self.rgb_kanallarini_goster,
            bg="#1d4ed8", fg="#fbcfe8", font=("Arial", 9, "bold")
        )
        self.btn_rgb_kanallar.pack(pady=3, fill="x", padx=30)

        self.btn_hsv_kanallar = tk.Button(
            self.root,
            text="C. HSV Dönüşümü (H, S, V Kanalları)",
            command=self.hsv_kanallarini_goster,
            bg="#6d28d9", fg="#a5f3fc", font=("Arial", 9, "bold")
        )
        self.btn_hsv_kanallar.pack(pady=3, fill="x", padx=30)

        self.btn_gri_renklendir = tk.Button(
            self.root,
            text="D. Gri Görüntüyü 8 Renk Aralığına Böl ve Göster",
            command=self.gri_renklendir_goster,
            bg="#be185d", fg="#fef08a", font=("Arial", 9, "bold")
        )
        self.btn_gri_renklendir.pack(pady=3, fill="x", padx=30)

    def goruntu_oku(self):
        dosya = filedialog.askopenfilename(
            title="Bir Görüntü Seçin",
            filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp *.tif")]
        )
        if dosya:
            self.secilen_dosya_yolu = dosya
            self.orijinal_resim = cv2.imread(self.secilen_dosya_yolu)
            if self.orijinal_resim is not None:
                h, w, c = self.orijinal_resim.shape
                self.lbl_bilgi.config(text=f"Seçilen dosya ({w}x{h}, {c} kanal)", fg="#155724")
                print(f"Basariyla okundu: {self.secilen_dosya_yolu} | Boyut: {w}x{h} | Kanal: {c}")
                cv2.imshow("Secilen Orijinal Goruntu", self.orijinal_resim)
                cv2.waitKey(1)
            else:
                self.lbl_bilgi.config(text="Hata: Resim okunamadı!", fg="#d32f2f")
        else:
            print("Dosya secme islemi iptal edildi.")

    def analiz_et_ve_excel_aktar(self):
        if self.orijinal_resim is None:
            messagebox.showwarning("Uyarı", "Lütfen önce Görüntü Oku butonuna basın!")
            return

        # 1. Gri tonlamalı görüntü oku, boyut ve kanal göster
        gri_resim = cv2.imread(self.secilen_dosya_yolu, cv2.IMREAD_GRAYSCALE)
        if len(gri_resim.shape) == 2:
            h_gri, w_gri = gri_resim.shape
            c_gri = 1
        else:
            h_gri, w_gri, c_gri = gri_resim.shape
        print("\n--- 1. Gri Tonlamalı Görüntü ---")
        print(f"Boyutlar (Yükseklik x Genişlik): {h_gri} x {w_gri} | Kanal Sayısı: {c_gri}")

        # 2. Renkli görüntü boyut ve RGB kanallarını göster
        h_renkli, w_renkli, c_renkli = self.orijinal_resim.shape
        print("\n--- 2. Renkli Görüntü ---")
        print(f"Boyutlar (Yükseklik x Genişlik): {h_renkli} x {w_renkli} | Kanal Sayısı (BGR): {c_renkli}")

        # 4. Rastgele bir piksel seçerek koordinat ve RGB değerlerini ekrana yazdır
        rand_y = random.randint(0, h_renkli - 1)
        rand_x = random.randint(0, w_renkli - 1)
        b_val, g_val, r_val = self.orijinal_resim[rand_y, rand_x]
        print("\n--- 4. Rastgele Piksel ---")
        print(f"Koordinat (Y, X): ({rand_y}, {rand_x}) -> R: {int(r_val)}, G: {int(g_val)}, B: {int(b_val)}")

        # 3. Piksel koordinatlarını ve kanal değerlerini Excel'e aktar
        max_h = min(h_renkli, 150)
        max_w = min(w_renkli, 150)

        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Piksel_RGB"
        ws.append(["Y", "X", "R", "G", "B"])

        for y in range(max_h):
            for x in range(max_w):
                b_px, g_px, r_px = self.orijinal_resim[y, x]
                ws.append([y, x, int(r_px), int(g_px), int(b_px)])

        excel_adi = "piksel_koordinat_rgb.xlsx"
        wb.save(excel_adi)
        print(f"\n--- 3. Excel Aktarımı ---")
        print(f"İlk {max_h}x{max_w} piksel '{excel_adi}' dosyasına aktarıldı.")
        self.lbl_bilgi.config(text=f"Analiz & Excel ({excel_adi}) tamamlandı", fg="#0f766e")

    def rgb_kanallarini_goster(self):
        if self.orijinal_resim is None:
            messagebox.showwarning("Uyarı", "Lütfen önce Görüntü Oku butonuna basın!")
            return

        # 5. görev: R, G ve B kanallarını renklendirmeden gri tonlu yoğunluk olarak göster
        b, g, r = cv2.split(self.orijinal_resim)

        print("\n--- 5. RGB Kanal Ortalamaları ve Farkları ---")
        print(f"R ort: {np.mean(r):.2f} | G ort: {np.mean(g):.2f} | B ort: {np.mean(b):.2f}")
        print(f"R-G fark ortalaması: {np.mean(cv2.absdiff(r, g)):.2f} | R-B fark ortalaması: {np.mean(cv2.absdiff(r, b)):.2f}")

        r_gri_bgr = cv2.cvtColor(r, cv2.COLOR_GRAY2BGR)
        g_gri_bgr = cv2.cvtColor(g, cv2.COLOR_GRAY2BGR)
        b_gri_bgr = cv2.cvtColor(b, cv2.COLOR_GRAY2BGR)

        dortlu_rgb = np.hstack((self.orijinal_resim, r_gri_bgr, g_gri_bgr, b_gri_bgr))

        max_w = 1400
        h, w, _ = dortlu_rgb.shape
        if w > max_w:
            oran = max_w / float(w)
            dortlu_rgb = cv2.resize(dortlu_rgb, (max_w, int(h * oran)), interpolation=cv2.INTER_AREA)

        cv2.imshow("5. Orijinal | R (Gri Ton) | G (Gri Ton) | B (Gri Ton)", dortlu_rgb)
        cv2.waitKey(1)

    def hsv_kanallarini_goster(self):
        if self.orijinal_resim is None:
            messagebox.showwarning("Uyarı", "Lütfen önce Görüntü Oku butonuna basın!")
            return

        hsv = cv2.cvtColor(self.orijinal_resim, cv2.COLOR_BGR2HSV)
        h, s, v = cv2.split(hsv)

        h_bgr = cv2.cvtColor(h, cv2.COLOR_GRAY2BGR)
        s_bgr = cv2.cvtColor(s, cv2.COLOR_GRAY2BGR)
        v_bgr = cv2.cvtColor(v, cv2.COLOR_GRAY2BGR)

        uclu_hsv = np.hstack((h_bgr, s_bgr, v_bgr))

        max_w = 1200
        uh, uw, _ = uclu_hsv.shape
        if uw > max_w:
            oran = max_w / float(uw)
            uclu_hsv = cv2.resize(uclu_hsv, (max_w, int(uh * oran)), interpolation=cv2.INTER_AREA)

        cv2.imshow("6. H (Hue - Renk Tonu) | S (Saturation - Doygunluk) | V (Value - Parlaklik)", uclu_hsv)
        cv2.waitKey(1)

    def gri_renklendir_goster(self):
        if self.orijinal_resim is None:
            messagebox.showwarning("Uyarı", "Lütfen önce Görüntü Oku butonuna basın!")
            return

        # 7. görev: Gri tonlamalı görüntüyü 256 / 8 = 32 adımla 8 aralığa böl ve döngü ile renklendir
        gri = cv2.cvtColor(self.orijinal_resim, cv2.COLOR_BGR2GRAY)
        renkli_cikti = np.zeros((gri.shape[0], gri.shape[1], 3), dtype=np.uint8)

        # Her 32'lik dilim için ayrı bir BGR rengi:
        # 0-32, 32-64, 64-96, 96-128, 128-160, 160-192, 192-224, 224-256
        renk_paleti = [
            [128, 0, 0],     # 0 - 32   : Koyu Mavi
            [255, 0, 0],     # 32 - 64  : Mavi
            [255, 255, 0],   # 64 - 96  : Camgöbeği (Cyan)
            [0, 255, 0],     # 96 - 128 : Yeşil
            [0, 255, 255],   # 128 - 160: Sarı
            [0, 165, 255],   # 160 - 192: Turuncu
            [0, 0, 255],     # 192 - 224: Kırmızı
            [255, 0, 255],   # 224 - 256: Macenta (Mor-Pembe)
        ]

        adim = 256 // 8  # 32

        for i in range(8):
            alt_sinir = i * adim
            ust_sinir = (i + 1) * adim if i < 7 else 256

            if i < 7:
                maske = (gri >= alt_sinir) & (gri < ust_sinir)
            else:
                maske = (gri >= alt_sinir) & (gri <= 255)

            renkli_cikti[maske] = renk_paleti[i]

        yan_yana = np.hstack((self.orijinal_resim, renkli_cikti))

        max_w = 1100
        yh, yw, _ = yan_yana.shape
        if yw > max_w:
            oran = max_w / float(yw)
            yan_yana = cv2.resize(yan_yana, (max_w, int(yh * oran)), interpolation=cv2.INTER_AREA)

        print("7. görev: Gri görüntü 8 aralığa (0-32, 32-64, ..., 224-256) bölünüp döngü ile renklendirildi.")
        cv2.imshow("7. Orijinal Goruntu | 8 Araliga Bolunmus Renkli Goruntu", yan_yana)
        cv2.waitKey(1)

    def goruntu_negatifi(self):
        if self.orijinal_resim is None:
            print("Önce bir resim yüklemelisiniz!")
            return

        negatif_resim = 255 - self.orijinal_resim
        print("Görüntü negatifi başarıyla alındı.")
        cv2.imshow("Goruntu Negatifi", negatif_resim)
        cv2.waitKey(1)
        cv2.imwrite("/Users/macbook/Desktop/negatif_sonuc.jpg", negatif_resim)

    def tuz_biber_gurultusu(self):
        if self.orijinal_resim is None:
            messagebox.showwarning("Uyarı", "Önce bir resim yüklemelisiniz!")
            return

        image = self.orijinal_resim.copy()
        s_vs_p = 0.5
        amount = 0.04
        noisy = np.copy(image)

        num_salt = int(np.ceil(amount * image.size * s_vs_p))
        coords = [np.random.randint(0, i - 1, num_salt) for i in image.shape[:2]]
        noisy[tuple(coords)] = 255

        num_pep = int(np.ceil(amount * image.size * s_vs_p))
        coords = [np.random.randint(0, i - 1, num_pep) for i in image.shape[:2]]
        noisy[tuple(coords)] = 0

        print("Tuz & Biber gürültüsü başarıyla eklendi.")
        cv2.imshow("Tuz ve Biber Gurultusu", noisy)
        cv2.waitKey(1)
        cv2.imwrite("/Users/macbook/Desktop/tuz_biber_sonuc.jpg", noisy)

    def gama_donusumu(self):
        if self.orijinal_resim is None:
            print("Önce bir resim yüklemelisiniz!")
            return

        gamma = 2.2
        normalized = self.orijinal_resim / 255.0
        gama_resim = np.power(normalized, gamma) * 255.0
        gama_resim = np.uint8(gama_resim)

        print(f"Gama dönüşümü (gamma={gamma}) başarıyla uygulandı.")
        cv2.imshow(f"Gama Donusumu (g={gamma})", gama_resim)
        cv2.waitKey(1)
        cv2.imwrite("/Users/macbook/Desktop/gama_sonuc.jpg", gama_resim)

    def griye_cevir(self):
        if self.orijinal_resim is None:
            self.lbl_bilgi.config(text="Önce görüntü seçmelisiniz!", fg="#d32f2f")
            print("Uyari: Once bir görüntü okumalisiniz!")
            return
        gri_resim = cv2.cvtColor(self.orijinal_resim, cv2.COLOR_BGR2GRAY)
        cv2.imwrite("/Users/macbook/Desktop/arayuz_gri_resim.jpg", gri_resim)
        print("Gri resim masaüstüne kaydedildi.")
        cv2.imshow("Griye Donusturulmus", gri_resim)
        cv2.waitKey(1)

    def blok_ekle(self):
        if self.orijinal_resim is None:
            self.lbl_bilgi.config(text="Önce görüntü seçmelisiniz!", fg="#d32f2f")
            print("Uyari: Once bir görüntü okumalisiniz!")
            return
        yeni_goruntu = self.orijinal_resim.copy()
        h, w, _ = yeni_goruntu.shape
        yeni_goruntu[50:60, 50:60] = [255, 255, 255]
        yeni_goruntu[h-70:h-60, w-70:w-60] = [255, 255, 255]
        cv2.imwrite("/Users/macbook/Desktop/arayuz_kose_bloklu.jpg", yeni_goruntu)
        print("Fotografa bloklar eklendi.")
        cv2.imshow("10x10 Beyaz Bloklar", yeni_goruntu)
        cv2.waitKey(1)

    def dpi_dusur(self):
        if self.orijinal_resim is None:
            self.lbl_bilgi.config(text="Önce görüntü seçmelisiniz!", fg="#d32f2f")
            print("Uyari: Once bir görüntü okumalisiniz!")
            return
        h_orijinal, w_orijinal, _ = self.orijinal_resim.shape
        yeni_genislik = w_orijinal // 2
        yeni_yukseklik = h_orijinal // 2
        dusuk_dpi_resim = cv2.resize(self.orijinal_resim, (yeni_genislik, yeni_yukseklik), interpolation=cv2.INTER_LINEAR)
        self.lbl_bilgi.config(text=f"DPI Dusuruldu: {yeni_genislik}x{yeni_yukseklik}", fg="#721c24")
        print(f"Yeni Çözünürlük: {yeni_genislik}x{yeni_yukseklik}")
        cv2.imwrite("/Users/macbook/Desktop/arayuz_dpi_dusuk.jpg", dusuk_dpi_resim)
        cv2.imshow("DPI Dusurulmus Goruntu", dusuk_dpi_resim)
        cv2.waitKey(1)

    def anlamsiz_biti_cikar(self):
        if self.orijinal_resim is None:
            self.lbl_bilgi.config(text="Önce görüntü seçmelisiniz!", fg="#d32f2f")
            print("Uyari: Once bir görüntü okumalisiniz!")
            return

        gri = cv2.cvtColor(self.orijinal_resim, cv2.COLOR_BGR2GRAY)
        anlamsiz_bit_cikarilmis = cv2.bitwise_and(gri, 254)
        fark_goruntusu = cv2.absdiff(gri, anlamsiz_bit_cikarilmis)
        fark_goruntusu_gorunur = cv2.multiply(fark_goruntusu, 50)

        self.lbl_bilgi.config(text="Bit Çıkarıldı ve Fark Görüntülendi", fg="#563d7c")
        print("En anlamsız bit çıkarıldı ve fark görüntüsü hesaplandı.")

        cv2.imwrite("/Users/macbook/Desktop/arayuz_anlamsiz_bit_cikarilmis.jpg", anlamsiz_bit_cikarilmis)
        cv2.imwrite("/Users/macbook/Desktop/arayuz_fark_goruntusu.jpg", fark_goruntusu_gorunur)

        uc_lu_yan_yana = np.hstack((gri, anlamsiz_bit_cikarilmis, fark_goruntusu_gorunur))
        cv2.imshow("Sol: Orijinal | Orta: Bit Cikarilmis | Sag: Fark Goruntusu", uc_lu_yan_yana)
        cv2.waitKey(1)

    def laplace_islemi(self):
        if self.orijinal_resim is None:
            print("Önce bir resim yüklemelisiniz!")
            return

        gri = cv2.cvtColor(self.orijinal_resim, cv2.COLOR_BGR2GRAY)
        laplace_cikti = cv2.Laplacian(gri, cv2.CV_64F)
        laplace_cikti = cv2.convertScaleAbs(laplace_cikti)

        print("Laplace işlemi başarıyla uygulandı.")
        cv2.imshow("Laplace Kenar Tespiti", laplace_cikti)
        cv2.waitKey(1)
        cv2.imwrite("/Users/macbook/Desktop/laplace_sonuc.jpg", laplace_cikti)

    def bit_donustur(self, seviye):
        if self.orijinal_resim is None:
            self.lbl_bilgi.config(text="Önce görüntü seçmelisiniz!", fg="#d32f2f")
            print("Uyari: Once bir görüntü okumalisiniz!")
            return

        gri = cv2.cvtColor(self.orijinal_resim, cv2.COLOR_BGR2GRAY)
        faktor = 256 // seviye
        yeni_gri = (gri // faktor) * faktor

        self.lbl_bilgi.config(text=f"Görüntü {seviye} Seviye Yapıldı", fg="#17899d")
        print(f"Goruntu {seviye} seviye gri tona dönüştürüldü.")

        dosya_adi = f"/Users/macbook/Desktop/arayuz_{seviye}_seviye.jpg"
        cv2.imwrite(dosya_adi, yeni_gri)

        cv2.imshow(f"Gri Seviye - {seviye} Bit", yeni_gri)
        cv2.waitKey(1)


if __name__ == "__main__":
    root = tk.Tk()
    app = GoruntuEditorApp(root)
    root.mainloop()