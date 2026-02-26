class okul:

    def __init__(self,şube,öğretmen,branş,mevcut): 
        self.şube = şube 
        self.öğretmen = öğretmen
        self.branş = branş
        self.mevcut = mevcut

    
    def okul_bilgisi(self):
        print("-"*45)
        print("***OKUL BİLGİLERİ***")
        print(f"Şube: {self.şube}\nÖğretmen: {self.öğretmen}\nBranş: {self.branş}\nMevcut: {self.mevcut}")
        print("-"*45)
        input("Devam etmek için Enter tuşuna basınız...")
    
    def branş_değiştir(self):
        yeni_branş = input("Yeni branşı giriniz: ")
        print("Eski branş: ",self.branş)
        self.branş = yeni_branş
        print("-"*45)
        print("Branş bilgileri güncellendi.")
        print(f"Şube: {self.şube}\nÖğretmen: {self.öğretmen}\nBranş: {self.branş}\nMevcut: {self.mevcut}")
        print("-"*45)
        input("Devam etmek için Enter tuşuna basınız...")

    def mevcut_güncelle(self):
        yeni_mevcut = int(input("Yeni mevcut sayısını giriniz: "))
        print("Eski mevcut: ",self.mevcut)
        self.mevcut = yeni_mevcut
        print("-"*45)
        print("Mevcut bilgisi güncellendi.")
        print(f"Şube: {self.şube}\nÖğretmen: {self.öğretmen}\nBranş: {self.branş}\nMevcut: {self.mevcut}")
        print("-"*45)
        input("Devam etmek için Enter tuşuna basınız...")

    
    def öğretmen_değiştir(self):
        yeni_öğretmen = input("Yeni öğretmen adını giriniz: ")
        print("Eski öğretmen: ",self.öğretmen)
        self.öğretmen = yeni_öğretmen
        print("-"*45)
        print("Öğretmen bilgisi güncellendi.")
        print(f"Şube: {self.şube}\nÖğretmen: {self.öğretmen}\nBranş: {self.branş}\nMevcut: {self.mevcut}")
        print("-"*45)
        input("Devam etmek için Enter tuşuna basınız...")

    
    def şube_değiştir(self):
        yeni_şube = input("Yeni şube adını giriniz: ")
        print("Eski şube: ",self.şube)
        self.şube = yeni_şube
        print("-"*45)
        print("Şube bilgisi güncellendi.")
        print(f"Şube: {self.şube}\nÖğretmen: {self.öğretmen}\nBranş: {self.branş}\nMevcut: {self.mevcut}")
        print("-"*45)
        input("Devam etmek için Enter tuşuna basınız...")



okul_1 = okul("11C","Ayşe","Fen",30)

while True:

    şube_adı = input("Şube adını giriniz: ")
    öğretmen_adı = input("Öğretmen adını giriniz: ")
    branş_adı = input("Branş adını giriniz: ")
    mevcut_sayısı = input("Mevcut sayısını giriniz: ")
    sınıf_olustur = okul(şube_adı,öğretmen_adı,branş_adı,mevcut_sayısı)

    print("*** Hoşgeldiniz ***")
    seçim = input("1- Okul bilgilerini göster\n2- Şube değiştir\n3- Öğretmen değiştir\n4- Branş değiştir\n5- Mevcut güncelle\n6- Çıkış\nSeçiminiz: ")

    if seçim == "1":
        okul_1.okul_bilgisi()
    elif seçim == "2":
        okul_1.şube_değiştir()
    elif seçim == "3":
        okul_1.öğretmen_değiştir()
    elif seçim == "4":
        okul_1.branş_değiştir()
    elif seçim == "5":
        okul_1.mevcut_güncelle()
    elif seçim == "6":
        print("İşlem Bitti")
        break