
tel_rehberi = dict() # Boş bir sözlük oluşturduk    

def telno_ekle(x):
    print("\n***Numara Ekleme Ekranına Hoşgeldiniz***")
    no_isim_al = input("Lütfen numara eklemek istediğiniz kişinin adını girin: ")
    telefon_no_al = input("Lütfen numara eklemek istediğiniz kişinin numarasını girin: ")

    x = tel_rehberi.setdefault(no_isim_al,telefon_no_al) # setdefault() metodu, sözlüğe yeni bir anahtar-değer çifti ekler.
    print(f"{no_isim_al} adlı kişinin numarası {telefon_no_al} olarak eklendi.")


def rehber_göster(x):
    print("\n***Telefon Rehberi***")
    kişi_sayısı = len(x) # len() fonksiyonu, sözlükteki anahtar-değer çiftlerinin sayısını döndürür. Bu sayede, rehberde kaç kişinin olduğunu öğrenebiliriz.
    print(f"Rehberde {kişi_sayısı} kişi bulunmaktadır.")
    for i,j in x.items():
        print(i,":",j)


def numara_sil(x):
    print("\n***Numara Silme Ekranına Hoşgeldiniz***")
    silinecek_isim = input("Lütfen numarasını silmek istediğiniz kişinin adını girin:")
    x.pop(silinecek_isim) # pop() metodu, belirtilen anahtara karşılık gelen değeri sözlükten kaldırır ve döndürür.
    print(f"{silinecek_isim} adlı kişinin numarası rehberden silindi.")


while True:
    print("\n") # Yeni bir satır ekleyerek kullanıcı arayüzünü daha okunabilir hale getiriyoruz.
    print("*** Hoşgeldiniz ***")
    print("Lütfen seçim yapınız:")
    seçim = int(input("1-Numara Ekle\n2-Rehberi Göster\n3-Numara Sil\n4-Çıkış\nSeçiminiz:"))

    if seçim == 1:
        telno_ekle(tel_rehberi)
    elif seçim == 2:
        rehber_göster(tel_rehberi)
    elif seçim == 3:
        numara_sil(tel_rehberi)
    elif seçim == 4:
        print("Çıkış yapıldı.")
        break
    else:
        print("Geçersiz seçim, lütfen tekrar deneyin.")