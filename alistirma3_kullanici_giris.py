
# db_ka="admin"
# db_ps=1234

# while True:

#     kullanici_adi = input("Lütfen kullanıcı adınızı giriniz: ")
#     kullanici_ps = int(input("Lütfen şifrenizi giriniz: "))
    
#     if db_ka == kullanici_adi and db_ps == kullanici_ps:
#         print("Hoşgeldiniz:", kullanici_adi)
#         break
#     elif db_ka != kullanici_adi and db_ps == kullanici_ps:
#         print("Kullanıcı adınız yanlış, lütfen tekrar deneyiniz.")
#     elif db_ka == kullanici_adi and db_ps != kullanici_ps:
#         print("Şifreniz yanlış, lütfen tekrar deneyiniz.")
#         print("Şifrenizi değiştirmek ister misiniz? E/H")
#         cevap = input()
#         if cevap == "E":
#             print("Şifreniz değiştiriliyor...")
#             yeni_ps = int(input("Lütfen yeni şifrenizi giriniz: "))
#             db_ps = yeni_ps
#             print("Şifreniz başarıyla değiştirildi.")
#     else:
#         print("Kullanıcı adınız ve şifreniz yanlış, lütfen tekrar deneyiniz.")


# For döngülü örnek

for i in range(3):
    sifre = input("Lütfen şifrenizi giriniz: ")
    if not sifre:
        print("Şifre boş bırakılamaz, lütfen tekrar deneyiniz.")
    elif len(sifre) in range(3,8):
        print("Yeni sifreniz:",sifre)
        break
    elif i == 2:
        print("3 kere yanlış denediniz, lütfen 15 dakika sonra tekrar deneyiniz.")
    else:
        print("Şifreniz 3 ile 8 karakter arasında olmalıdır, lütfen tekrar deneyiniz.")



