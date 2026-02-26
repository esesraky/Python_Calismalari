# Kalıtım ve Miras 
# Kalıtım, bir sınıfın özelliklerini ve davranışlarını başka bir sınıfa aktarmasıdır. 
# Miras ise, bir sınıfın başka bir sınıftan türetilmesiyle oluşan ilişkiyi ifade eder. 
# Kalıtım ve miras, nesne yönelimli programlamada önemli kavramlardır ve kodun yeniden kullanılabilirliğini artırır.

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
    
class müdür(okul): # müdür sınıfı, okul sınıfından türetilmiştir.
    def __init__(self,şube,öğretmen,branş,mevcut,kıdem):
        super().__init__(şube,öğretmen,branş,mevcut) # super() fonksiyonu, okul sınıfının __init__ metodunu çağırarak müdür sınıfına miras verir.
        self.kıdem = kıdem

    def okul_bilgisi(self): # burada okul sınıfını müdür sınıfıyla ezdik ve fonksiyon adını aynı aldık çünkü fonksiyon adı farkklı olursa fanksiyon ezme işlemi gerçekleşmez.
        print("-"*45)
        print("***OKUL BİLGİLERİ***")
        print(f"Şube: {self.şube}\nÖğretmen: {self.öğretmen}\nBranş: {self.branş}\nMevcut: {self.mevcut}\nKıdem: {self.kıdem}")
        print("-"*45)
    
yönetici = müdür("12B","Mehmet","Teknoloji",30,"Müdür Yardımcısı")
yönetici.okul_bilgisi()