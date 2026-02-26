class okul:

    def __init__(self,şube,öğretmen,branş,mevcut,maaş): 
        self.şube = şube 
        self.öğretmen = öğretmen
        self.branş = branş
        self.mevcut = mevcut
        self.maaş = maaş

    
    def okul_bilgisi(self):
        print("-"*45)
        print("***OKUL BİLGİLERİ***")
        print(f"Şube: {self.şube}\nÖğretmen: {self.öğretmen}\nBranş: {self.branş}\nMevcut: {self.mevcut}")
        print("-"*45)
    
    def branş_değiştir(self):
        yeni_branş = input("Yeni branşı giriniz: ")
        print("Eski branş: ",self.branş)
        self.branş = yeni_branş
        print("-"*45)
        print("Branş bilgileri güncellendi.")
        print(f"Şube: {self.şube}\nÖğretmen: {self.öğretmen}\nBranş: {self.branş}\nMevcut: {self.mevcut}")
        print("-"*45)
    
    def maaş_göster(self):
        print("-"*45)
        print(f"{self.öğretmen} öğretmeninin maaşı: {self.maaş} TL")
        print("-"*45)

class müdür(okul): 
    print("Yönetici Paneli")

    def __init__(self,şube,öğretmen,branş,mevcut,maaş,kıdem):
        super().__init__(şube,öğretmen,branş,mevcut,maaş) 
        self.kıdem = kıdem

    def okul_bilgisi(self): 
        print("-"*45)
        print("***OKUL BİLGİLERİ***")
        print(f"Şube: {self.şube}\nÖğretmen: {self.öğretmen}\nBranş: {self.branş}\nMevcut: {self.mevcut}\nKıdem: {self.kıdem}")
        print("-"*45)

    def zam_yap(self):
        print(f"Zam ekranına hoşgeldiniz ")
        zam_miktarı = int(input("Zam miktarını TL cinsinden giriniz: "))
        self.maaş = int(self.maaş) + zam_miktarı
        print(f"{self.öğretmen} öğretmeninin maaşına {zam_miktarı} kadar zam yapılmıştır.")
        print(f"{self.öğretmen} öğretmeninin yeni maaşı: {self.maaş} TL")


şube_adı = input("Şube adını giriniz: ")
öğretmen_adı = input("Öğretmen adını giriniz: ")
branş_adı = input("Branş adını giriniz: ")
mevcut_sayısı = input("Mevcut sayısını giriniz: ")
maaş_gir = int(input("Maaş miktarını giriniz: "))
print("--- BU ALANI SADECE YÖNETİCİ İSENİZ DOLDURUNUZ ---")
kıdem_bilgisi = input("Kıdem bilgisini giriniz: ")
if not kıdem_bilgisi:
    print("Öğretmen girişi yapıldı.")
sınıf_olıustur = input("Sınıf Oluşturunuz: ")

while True:

    if not kıdem_bilgisi:
        sınıf_olıustur = okul(şube_adı, öğretmen_adı, branş_adı, mevcut_sayısı, maaş_gir)
        seçim = input("1-Okul Bilgisi\n2-Branş Değiştir\n3-Maaş Göster\nSeçiminiz: ")

        if seçim == "1":
            sınıf_olıustur.okul_bilgisi()
            input("Devam etmek için Enter tuşuna basınız...")
        elif seçim == "2":
            sınıf_olıustur.branş_değiştir()
            input("Devam etmek için Enter tuşuna basınız...")
        elif seçim == "3":
            sınıf_olıustur.maaş_göster()
            input("Devam etmek için Enter tuşuna basınız...")
        else:
            print("Geçersiz seçim. Lütfen 1, 2 veya 3 giriniz.")
            input("Devam etmek için Enter tuşuna basınız...")
    
    else:
        sınıf_olıustur = müdür(şube_adı, öğretmen_adı, branş_adı, mevcut_sayısı, maaş_gir, kıdem_bilgisi)
        seçim = input("1-Okul Bilgisi\n2-Zam Yap\nSeçiminiz: ")

        if seçim == "1":
            sınıf_olıustur.okul_bilgisi()
            input("Devam etmek için Enter tuşuna basınız...")
        elif seçim == "2":
            sınıf_olıustur.zam_yap()
            input("Devam etmek için Enter tuşuna basınız...")
        else:
            print("Geçersiz seçim. Lütfen 1 veya 2 giriniz.")
            input("Devam etmek için Enter tuşuna basınız...")

