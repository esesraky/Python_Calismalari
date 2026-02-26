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
        print(f"{self.öğretmen} öğretmeninin maaşı: {self.maaş} TL")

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


while True:

    print("*** Hoşgeldiniz ***")
    seçim = input("1-Öğretmen Girişi\n2-Müdür Girişi\nSeçiminiz: ")


    if seçim == "1":
        şube_adı = input("Şube adını giriniz: ")
        öğretmen_adı = input("Öğretmen adını giriniz: ")
        branş_adı = input("Branş adını giriniz: ")
        mevcut_sayısı = input("Mevcut sayısını giriniz: ")
        maaş_miktarı = input("Maaş miktarını giriniz: ")
        sınıf_olıustur = input("Sınıf Oluşturunuz: ")

        sınıf_olustur = okul(şube_adı, öğretmen_adı, branş_adı, mevcut_sayısı, maaş_miktarı)
        print("Sınıfınız Oluşturuldu.")
        tercih_yap = input("1- Okul bilgilerini göster\n2- Branş değiştir\n3- Maaş göster\nSeçiminiz: ")

        if tercih_yap == "1":
            sınıf_olustur.okul_bilgisi()
        elif tercih_yap == "2":
            sınıf_olustur.branş_değiştir()
        elif tercih_yap == "3":
            sınıf_olustur.maaş_göster()
        else:
            print("İşlem Bitti")
            break


    elif seçim == "2":
        şube_adı = input("Şube adını giriniz: ")
        öğretmen_adı = input("Öğretmen adını giriniz: ")
        branş_adı = input("Branş adını giriniz: ")
        mevcut_sayısı = input("Mevcut sayısını giriniz: ")
        maaş_miktarı = input("Zam miktarını giriniz: ")
        kıdem_bilgisi = input("Kıdem bilgisini giriniz: ")
        sınıf_olıustur = input("Sınıf Oluşturunuz: ")

        sınıf_olustur = müdür(şube_adı, öğretmen_adı, branş_adı, mevcut_sayısı, maaş_miktarı, kıdem_bilgisi)
        print("Yönetici Sınıfınız Oluşturuldu.")

        tercih = input("1- Okul bilgilerini göster\n2- Zam yap\nSeçiminiz: ")

        if tercih == "1":
            sınıf_olustur.okul_bilgisi()
        elif tercih == "2":
            sınıf_olustur.zam_yap()
        else:
            print("İşlem Bitti")
            break
    else:
        print("İşlem Bitti")
        break     