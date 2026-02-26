# OOP (object-oriented programming) yani nesne tabanlı programlama, yazılım geliştirme sürecinde kodun daha düzenli, 
# okunabilir ve yeniden kullanılabilir hale gelmesini sağlayan bir programlama paradigmasıdır.
# OOP, gerçek dünya nesnelerini modelleyerek programlama yapmayı amaçlar. Bu yaklaşım, kodun daha modüler ve esnek olmasını sağlar.

# Sınıf (Class): Sınıf, bir nesnenin özelliklerini ve davranışlarını tanımlayan bir şablondur. Sınıf, bir nesnenin nasıl oluşturulacağını ve nasıl davranacağını belirler.
# Nesne (Object): Nesne, bir sınıfın örneğidir. Nesne, sınıfın tanımladığı özelliklere ve davranışlara sahip bir varlıktır. Bir sınıftan birden fazla nesne oluşturulabilir.

class galeri: # galeri adında bir sınıf tanımlanır. Sınıf, araçların bilgilerini tutmak ve bu bilgileri göstermek için kullanılır.
    araç_ismi = "Renault"
    araç_modeli = "Clio"
    araç_renk = "Sarı"
    km_bilgisi = 100000

    def araç_bilgisi(self): # self parametresi, sınıfın kendisini temsil eder ve sınıfın özelliklerine ve metotlarına erişmek için kullanılır.

        print(f"Araç Adı: {self.araç_ismi}\nAraç Modeli: {self.araç_modeli}\nAraç Rengi: {self.araç_renk}\nKm Bilgisi: {self.km_bilgisi}")

a_otomotiv = galeri() # galeri sınıfından a_otomotiv adında bir nesne oluşturulur. Bu nesne, galeri sınıfının özelliklerine ve metotlarına erişebilir.
a_otomotiv.araç_bilgisi() # a_otomotiv nesnesinin araç_bilgisi() metodu çağrılır. Bu metot, a_otomotiv nesnesinin özelliklerini ekrana yazdırır.

# init fonksiyonu, bir sınıfın örneği oluşturulduğunda otomatik olarak çağrılan özel bir metottur. Bu metot, sınıfın özelliklerini başlatmak için kullanılır.

class okul:
    def __init__(self,şube,öğretmen,bölüm,mevcut): # init fonksiyonu, okul sınıfının örneği oluşturulduğunda şube, öğretmen, bölüm ve mevcut gibi özelliklerin başlatılmasını sağlar.

        self.şube = şube # Burada self parametresi ile değişkenleri istenilen fonksiyon içerisinde kullanabiliriz.
        self.öğretmen = öğretmen
        self.bölüm = bölüm
        self.mevcut = mevcut

# Burada oluşturulan yapıcı fonksiyonu (init) bütün fonksiyonlarda kullanabiliriz. Hepsini kullanmak yerine işimize yarayan kısmı da ayrı olarak kullanabiliriz.
    
    def okul_bilgisi(self):
        print("-"*45)
        print("***OKUL BİLGİLERİ***")
        print(f"Şube: {self.şube}\nÖğretmen: {self.öğretmen}\nBölüm: {self.bölüm}\nMevcut: {self.mevcut}")
        print("-"*45)
    
    def okul_mevcut(self):
        print(f"Mevcut: {self.mevcut}")

birinci_okul = okul("11C","Ayşe","Sayısal",30)
birinci_okul.okul_bilgisi()

ikinci_okul = okul("11A","Ahmet","Eşit Ağırlık",28)
ikinci_okul.okul_bilgisi()

ikinci_okul.okul_mevcut()