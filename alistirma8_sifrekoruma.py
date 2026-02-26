
import subprocess as sp # subprocess modülünü içe aktarır, bu modül dış komutları çalıştırmak için kullanılır.
# bilgisayarımızda olan tüm programları bu modül ile çalıştırabiliriz.

psw = "123456"
kullanıcı_sifre = input("Lütfen şifrenizi giriniz: ")

if kullanıcı_sifre == psw:
    while True:
        print("****ŞİFRE KORUMA UYGULAMASINA HOŞGELDİNİZ****")

        secim_yap = input("1-Notepad\n2-Hesap Makinesi\nLütfen açmak istediğiniz programı seçiniz: ")

        if secim_yap == "1":
            sp.call("notepad.exe") # subprocess.call() fonksiyonu verilen komutu çalıştırır, burada "notepad.exe" komutunu çalıştırarak not defterini açar.
        elif secim_yap == "2":
            sp.call("calc.exe") # subprocess.call() fonksiyonu verilen komutu çalıştırır, burada "calc.exe" komutunu çalıştırarak hesap makinesini açar.

else:
    print("Şifre yanlış, lütfen tekrar deneyiniz.")

# Bu modulle bilgisayardaki uygulamaları açmak için programların bilgisayardaki konumunu bulabilmek için "everything" adlı programı kullanabilirsiniz. 
# Bu program bilgisayarınızdaki tüm dosya ve klasörleri hızlı bir şekilde aramanızı sağlar. 
# Programı açtıktan sonra arama çubuğuna açmak istediğiniz programın adını yazın ve çıkan sonuçlardan programın konumunu kopyalayarak subprocess.call() fonksiyonunda kullanabilirsiniz.