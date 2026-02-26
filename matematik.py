
carp = 4*5
bol = 10/2
print(carp)
print(bol)

hikaye = 'Ayşe\'nın en sevdiği ders matematiktir' #\ işaretini kullanarak tek tırnak içinde yazdığımız cümle içinde tek tırnak kullanabiliriz.
print(hikaye)

ad = "Ayşe"
soyad = "Yılmaz"

print(ad + " " + soyad) #stringleri birleştirmek için + işaretini kullanabiliriz.
print(ad, soyad) #stringleri birleştirmek için virgül de kullanabiliriz. Virgül kullanarak yazdığımızda araya boşluk eklenir.

print(ad*3) #stringi tekrar etmek için * işaretini kullanabiliriz. Bu örnekte ad değişkenini 3 kez yazdırır.

isim = "Ayşe"
isim1 = 27
print(type(isim)) #string veri tipini gösterir.
print(type(isim1)) #integer veri tipini gösterir.



isim2 = "Fatma"
d_yılı = 1997
yıl = 2026
yaş = yıl - d_yılı
print(isim2+"'nın","doğum yılı",d_yılı,"dir ve",yaş,"yaşındadır.") #string ve integer verileri birleştirmek için virgül kullanabiliriz. Virgül kullanarak yazdığımızda araya boşluk eklenir.


yas = int("27") #string bir sayıyı integer'a dönüştürmek için int() fonksiyonunu kullanabiliriz.
print(type(yas)) #int veri tipini gösterir.


sayi = float(200) #integer bir sayıyı float'a dönüştürmek için float() fonksiyonunu kullanabiliriz.
print(sayi) #200.0 olarak yazdırır.

