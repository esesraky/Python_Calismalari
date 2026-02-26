#Çekiliş Uygulaması

import random
import time
from datetime import datetime

a = datetime.now()

kullanıcılar = list()

def kullanıcı_ekle(x):
    print("-"*30)
    print("Kullanılcı Ekleme Ekranına Hoşgeldiniz")
    ekle = input("Lütfen kullanıcı adını giriniz: ")
    kullanıcılar.append(ekle)
    input("Kullanıcı eklendi. Devam etmek için Enter tuşuna basınız...")
    print("-"*30)

def kullanıcı_gör(x):
    say = 1
    print("-"*30)
    print("Kullanıcı Görüntüleme Ekranına Hoşgeldiniz")
    for i in x:
        print(str(say)+"-Kullanıcı Adı: ",i) # buradaki str() fonksiyonu sayıyı stringe çeviriyor ve kullanıcı adıyla birlikte yazdırıyor
        say += 1
    print("-"*30)
    input("Devam etmek için Enter tuşuna basınız...")

def sec(x):
    print("-"*30) 
    print("Çekiliş Tarihi : ",a.strftime("%d.%m.%Y %H:%M")) # çekiliş tarihini verir
    say=1
    print("-"*30) 
    kisi_seç = int(input("Kaç kişi seçilsin?: "))
    rastgele_seç = random.sample(x,kisi_seç) # random.sample() fonksiyonu verilen listeden belirtilen sayıda rastgele seçim yapar
    print("İlk kişi seçiliyor...")
    time.sleep(2)
    for i in rastgele_seç:
        print(str(say)+"-Kullanıcı Adı: ",i)
        say += 1
        print("Diğer kişi seçiliyor...")
        time.sleep(2) # time.sleep() fonksiyonu belirtilen süre kadar programın çalışmasını durdurur, burada 2 saniye bekletiyoruz.
    print("-"*30)
    input("Devam etmek için Enter tuşuna basınız...")

def karistir(x):
    print("-"*30)
    say = 1
    random.shuffle(x) # random.shuffle() fonksiyonu verilen listeyi rastgele karıştırır
    for i in x:
        print(str(say)+"-Kullanıcı Adı: ",i)
        say += 1
    print("-"*30)
    input("Devam etmek için Enter tuşuna basınız...")

while True:
    print("****ÇEKİLİS UYGULAMASINA HOŞGELDİNİZ****")
    secim = int(input("1-Kullanıcı Ekle\n2-Kullanıcı Görüntüle\n3-Karıştır\n4-Kullanıcı seç\nLütfen yapmak istediğiniz işlemi seçiniz: "))

    if secim == 1:
        kullanıcı_ekle(kullanıcılar)
    elif secim == 2:
        kullanıcı_gör(kullanıcılar)
    elif secim == 3:
        karistir(kullanıcılar)
    elif secim == 4:
        sec(kullanıcılar)
    else:
        print("Lütfen geçerli bir seçim yapınız")