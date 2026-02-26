#If Else Kosulları

süt_miktarı = int(input("Süt miktarını giriniz:"))
kasar_peyniri_sınırı = 11

if süt_miktarı<kasar_peyniri_sınırı:
    print("Süt mikarı kasar peyniri yapmak için yeterli değil.", süt_miktarı)
    print("Kaşar peyniri üretmek için gerekli olan süt miktarı:", kasar_peyniri_sınırı-süt_miktarı)

else:
    toplam_üretim = süt_miktarı/kasar_peyniri_sınırı
    print(f"Toplam üretim : {toplam_üretim:.2f}")


# elif

sayi = int(input("Bir sayı giriniz:"))
if sayi>0:
    print("Sayı pozitiftir.")
elif sayi<0:
    print("Sayı negatiftir.")  
else:
    print("Sayı sıfırdır.") 