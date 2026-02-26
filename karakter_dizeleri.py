#karakter dizeleri
büyükharfler = "ZEYNEP İYİ BİR MÜHENDİSTİR".lower() #büyük harfleri küçük harfe dönüştürür.
print(büyükharfler) 

küçükharfler = "zeynep iyi bir mühendisdir".upper() #küçük harfleri büyük harfe dönüştürür.
print(küçükharfler) 

ilkharf = "zeynep iyi bir mühendisdir".capitalize() #stringin ilk harfini büyük yapar.
print(ilkharf) 

tam_tersi = "zeYnEP İYİ BİR MÜHENDİSTİR".swapcase() #stringdeki büyük harfleri küçük, küçük harfleri büyük yapar.
print(tam_tersi) 

tam_tersi = tam_tersi.swapcase() #tam tersini tekrar ters yaparak orijinal haline getirir.
print(tam_tersi) 

sil = "***Zeynep***".strip("*") #stringin başındaki ve sonundaki * karakterlerini siler.
print(sil) 

print("Zeynep","Yalçın",sep="-") #stringleri birleştirirken araya - karakteri ekler. Esra-kaya olarak yazdırır.

print("Kisinin adi", end=": ") #print fonksiyonunun sonunda yeni satır yerine : karakteri ekler. Kisinin adi: olarak yazdırır.

#format fonsiyonu ile string içinde değişkenleri kullanabiliriz.
ad = "Zeynep"
soyad = "Yalçın" 
print(f"Adı: {ad}, Soyadı: {soyad}") #Adı: Zeynep, Soyadı: Yalçın olarak yazdırır.
print("Adı: {}\nSoyadı: {}\n".format(ad, soyad)) #Adı: Zeynep, Soyadı: Yalçın olarak yazdırır. format() fonksiyonu ile string içinde değişkenleri kullanabiliriz. {} içine değişkenlerin sırasına göre ad ve soyad yazılır.

yas = 27
print(f"Kişinin adı: {ad}\nKisinin soyadı: {soyad}\nKisinin yaşı: {yas}") #Kişinin adı: ZeynepKisinin soyadı: YalçınKisinin yaşı: 27 olarak yazdırır. format() fonksiyonu ile string içinde değişkenleri kullanabiliriz. {} içine değişkenlerin sırasına göre ad, soyad ve yas yazılır.

#string içinde özel karakterler kullanmak için \ karakterini kullanabiliriz. Örneğin \n yeni satır, \t tab boşluğu gibi özel karakterler vardır.
print("Zeynep\nYalçın") 
print("Zeynep\tYalçın") 


#input() fonksiyonu ile kullanıcıdan veri alabiliriz. input() fonksiyonu her zaman string veri tipinde veri alır.
ad = input("Adınızı giriniz: ") #Kullanıcıdan adını girmesini ister ve ad değişkenine atar.
soyad = input("Soyadınızı giriniz: ") 
print(f"Adınız: {ad}\nSoyadınız: {soyad}") 

kullanıcı_ps= int(input("Lütfen bir sayı giriniz: ")) 

