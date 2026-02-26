import time
# try expect kullanımı
# try except blokları, Python'da hata yönetimi için kullanılan bir yapıdır. 
# Bu bloklar, belirli bir kod parçasında oluşabilecek hataları yakalamak ve bu hatalara uygun şekilde tepki vermek için kullanılır.
# try bloğu, hata oluşabilecek kodu içerir. Eğer bu kodda bir hata oluşursa, Python otomatik olarak except bloğuna geçer ve burada belirtilen işlemi gerçekleştirir.
# except bloğu, try bloğunda oluşabilecek hataları yakalamak için kullanılır. Bu blokta, hata türüne göre farklı işlemler yapılabilir.

try:
    sayi = int(input("Lütfen bir sayı giriniz: "))
    sayi2 = int(input("Lütfen ikinci bir sayı giriniz: "))

    bölme = sayi / sayi2
    print("Bölme sonucu: ", bölme)

except ValueError: # ValueError, geçersiz bir değer girildiğinde ortaya çıkan bir hata türüdür. Örneğin, kullanıcı bir sayı yerine metin girdiğinde bu hata oluşur.
    print("Lütfen geçerli bir sayı giriniz.")
except ZeroDivisionError:
    print("Bir sayı sıfıra bölünemez.")

# except (ValueError, ZeroDivisionError) as e: # Yukarıdaki gibi ayrı ayrı yapmak yerine tek bir except bloğunda birden fazla hata türünü yakalayarak kodu daha temiz ve okunabilir hale getirebiliriz.
#     print("Hata oluştu: ", e)  

# finally bloğu, try except bloklarında kullanılan bir yapıdır. finally bloğu, try ve except bloklarından sonra gelen ve her durumda çalıştırılan bir kod bloğudur.
# finally bloğu, try bloğunda hata oluşsa da oluşmasa da her zaman çalışır. Bu blok, genellikle kaynakları serbest bırakmak veya temizleme işlemleri yapmak için kullanılır.

finally:
    sayaç = 5

    for i in range(5):
        time.sleep(1)
        print("Geri sayım: ", sayaç)
        sayaç -= 1
        if sayaç == 0:
            print("Geri sayım tamamlandı.")

