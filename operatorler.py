#Atama Operatörleri
a = 5
b = 10
a += 2 # a = a + 2  bu şekilde yazarak koddan tasarruf edebiliriz.
print(a) # 7
b -= 3 # b = b - 3
print(b) # 7
a**= 2 # a = a ** 2
print(a) # 49
a%= 3 # a = a % 3
print(a) # 1

#Karşılaştırma Operatörleri

db =1234
kullanici_sifre = int(input("Lütfen şifrenizi giriniz: "))
kontrol = db == kullanici_sifre 
print(kontrol) # True veya False dönecektir. 

kb=4321
kontrol2 = db != kb # != eşit değildir anlamına gelir.
print("kontrol2:", kontrol2) # True dönecektir. Çünkü db ve kb birbirine eşit değildir.

# <, >, <=, >= operatörleri de karşılaştırma operatörleridir.
liste1 = [1, 2, 3]
liste2 = [1, 2, 3, 4, 5]
kontrol3 = len(liste1) < len(liste2) # liste1'in uzunluğu liste2'nin uzunluğundan küçüktür.
print("kontrol3:", kontrol3) # True dönecektir. Çünkü liste1'in uzunluğu 3, liste2'nin uzunluğu ise 5'tir.

#Mantıksal Operatörler
# and, or, not operatörleri mantıksal operatörlerdir.

db_ps = 345
db_ka = "kale"
kullanici_adi = input("Lütfen kullanıcı adınızı giriniz: ")
kullanici_sifre = int(input("Lütfen şifrenizi giriniz: "))

kontrol4 = db_ps == kullanici_sifre and db_ka == kullanici_adi # Her iki koşulun da sağlanması gerekir.
print("kontrol4:", kontrol4) # True veya False dönecektir.

#kontrol5 = db_ps == kullanici_sifre or db_ka == kullanici_adi # Her iki koşuldan en az birinin sağlanması yeterlidir.
#print("kontrol5:", kontrol5) # True veya False dönecektir.
