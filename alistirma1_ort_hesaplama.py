
# vize_puanı = int(input("Vize puanınızı giriniz: "))
# final_puanı = int(input("Final puanınızı giriniz: "))
# ortalama = (vize_puanı * 0.4) + (final_puanı * 0.6) #vize puanının %40'ını ve final puanının %60'ını alarak ortalamayı hesaplar.
# print("*"*30) #30 adet * karakteri yazdırır. Görsel olarak ortalamayı vurgulamak için kullanılır.
# print(f"vize puanınız: {vize_puanı}\nfinal puanınız: {final_puanı}\nortalamanız: {ortalama}") #Kullanıcının girdiği vize ve final puanını ve hesaplanan ortalamayı yazdırır. format() fonksiyonu ile string içinde değişkenleri kullanabiliriz. {} içine değişkenlerin sırasına göre vize_puanı, final_puanı ve ortalama yazılır.
# print("*"*30) 

vize_puanı = int(input("Vize puanınızı giriniz: "))
final_puanı = int(input("Final puanınızı giriniz: "))
ortalama = (vize_puanı * 0.4) + (final_puanı * 0.6) #vize puanının %40'ını ve final puanının %60'ını alarak ortalamayı hesaplar.

if ortalama >= 85:
    print("Harf notunuz: AA",ortalama)
elif ortalama >= 70:
    print("Harf notunuz: BB",ortalama)
elif ortalama >= 60:
    print("Harf notunuz: CC",ortalama)
elif ortalama >= 50:
    print("Harf notunuz: DD",ortalama)
else:
    print("Ders Tekrarı Gereklidir. Harf notunuz: FF",ortalama)  