ates_durumu = float(input("Ateş dercenizi giriniz:"))
öksürük= input("Öksürüğünüz var mı? E/H:").lower()
baş_ağrısı= input("Baş ağrınız var mı? E/H:").lower()
gün = int(input("Kaç gündür bu durumdasınız?"))

if ates_durumu>=39:
    if gün>=3:
        print("*** UYARI Hastaneye gidiniz *** ")
    else:
        print("Ateşiniz sınırda, devam ederse hastaneye gitmelisiniz.")

if (ates_durumu>=39) and (öksürük=="e") and (baş_ağrısı=="e") and (gün>=3):
    print("*** UYARI ACİL Hastaneye gidiniz *** ")
    print("*** ACİL Durmunuz ciddi, hemen hastaneye gidiniz *** ")

elif (öksürük=="e") and (baş_ağrısı=="e") and (gün>=3):
    print("***Hatırlatma durumunuz bu şekilde devam ederse lütfen en yakın sağlık kuruluşuna gitmelisiniz.")

else:
    print("Ateş durumunuz 39 derecenin üstüne çıkarsa lütfen en yakın sağlık kuruluşuna gidiniz.")
    print("Ateşiniz: ", ates_durumu)

