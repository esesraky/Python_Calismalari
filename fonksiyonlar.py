# Fonksiyonlar birbirini tekrar eden kod bloklarını tek bir yerde toplayarak, kodun okunabilirliğini ve bakımını kolaylaştırır. 
# Fonksiyonlar, belirli bir görevi yerine getiren kod parçacıklarıdır ve genellikle bir isimle tanımlanır. 
# Fonksiyonlar, programın farklı yerlerinde çağrılarak kullanılabilirler.
# Fonksiyonlar, programın daha modüler ve okunabilir olmasını sağlar. 
# Fonksiyonlar, kodun tekrarını önler ve kodun daha kolay anlaşılmasını sağlar. 

# def topla():
#     a = int(input("Birinci sayıyı girin: "))
#     b = int(input("İkinci sayıyı girin: "))
#     print("Toplam: ", a + b)

# topla()
# # Bu örnekte, "topla" adlı bir fonksiyon tanımlanmıştır. Bu topla fonksiyonunu tekrar tekrar işlem yapmadan çağırarak kullanabiliriz.
# # Fonksiyon, kullanıcıdan iki sayı alır ve bu sayıların toplamını ekrana yazdırır.

# Fonksiyonlarda Parametre Kullanımı
# Fonksiyonlar, parametreler aracılığıyla dışarıdan veri alabilirler. Parametreler, fonksiyonun içine veri geçmek için kullanılır.

# def kullanici_bilgileri(ad,soyad,yaş,meslek):
#     print("*"*25)
#     print(f"Adınız : {ad}\nSoyadınız : {soyad}\nYaşınız : {yaş}\nMesleğiniz : {meslek}")
#     print("*"*25)

# ad = input("Adınızı girin: ")
# soyad = input("Soyadınızı girin: ")
# yaş = input("Yaşınızı girin: ")
# meslek = input("Mesleğinizi girin: ")

# kullanici_bilgileri(ad,soyad,yaş,meslek)
# # Bu örnekte, "kullanici_bilgileri" adlı bir fonksiyon tanımlanmıştır. Bu fonksiyon, ad, soyad, yaş ve meslek olmak üzere dört parametre alır.
# # Kullanıcıdan bu bilgileri alır ve ekrana yazdırır. Fonksiyon, kullanıcı bilgilerini düzenli bir şekilde ekrana yazdırmak için kullanılır. 
# kullanici_bilgileri("Ahmet","Yılmaz",30,"Mühendis")


#Return komutu, bir fonksiyonun sonucunu geri döndürmek için kullanılır. Return komutu, fonksiyonun çalışmasını durdurur ve belirtilen değeri çağıran koda geri gönderir.
# dış dünyada fonsiyondaki değerleri kullanmak için return kullanırız.

def toplama(a,b):
    toplam = a + b
    return a + b
x = toplama(5,10)
y= 7

print(x + y) 

#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Varsayılan Değerler
# Fonksiyon parametrelerinde belirli bir değeri varsayılan olarak atayabilirsiniz. Bu, fonksiyon çağrılırken o parametreye bir değer sağlanmazsa, varsayılan değerin kullanılmasını sağlar.

def kullanıcı(yıl=2026,isim="",soyisim="",departman="Boş bırakıldı"):
    print(f"Yıl:{yıl}\nİsim:{isim}\nSoyisim:{soyisim}\nDepartman:{departman}")

# isim = input("İsminizi girin: ")
# soyisim = input("Soyisminizi girin: ")
# departman = input("Departmanınızı girin: ")
kullanıcı()

#--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Global ve Yerel Değişkenler
# Global değişkenler, fonksiyonların dışında tanımlanan ve tüm programda erişilebilen değişkenlerdir. 
# Fonksiyonlarda dışarıdaki değişkenleri içerde kullanabiliyoruz. Ancak, fonksiyon içinde global değişkeni değiştirmek istiyorsak, global anahtar kelimesini kullanmamız gerekir.
# Yerel değişkenler ise, sadece tanımlandıkları fonksiyon içinde geçerli olan ve fonksiyon dışında erişilemeyen değişkenlerdir. Fonksiyon içindeki değişkenler yerel değişkenlerdir.


z = 10 # global değişken

def fonsiyon():
    global z
    z = 24

    print(z)

fonsiyon()