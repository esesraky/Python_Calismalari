# # split() metodu, bir string'i belirli bir ayırıcıya göre bölerek bir liste oluşturur.

veri_girisi = input("Lütfen bir cümle veya kelimegiriniz: ")

for i in veri_girisi.split():
    #print(i)
    print(i[0],end="") # i[0] ifadesi, i değişkeninin ilk karakterini temsil eder. 
    #end=" " ifadesi ise print fonksiyonunun sonunda bir boşluk karakteri ekler, böylece sonraki çıktılar aynı satırda devam eder.

# for a in veri_girisi: #bu şekilde de tek tek karakterlere erişebiliriz.

# deneme = "Merhaba Dünya"
# deneme = deneme.split() # split() metodu, deneme string'ini boşluk karakterine göre bölerek bir liste oluşturur.
# deneme = deneme.split("a") # split() metodu, deneme string'ini "a" karakterine göre bölerek bir liste oluşturur.
# print(deneme) # ['Merhaba', 'Dünya'] şeklinde bir liste oluşturur. 
# print(deneme[0]) # deneme[0] ifadesi, deneme listesinin ilk elemanını temsil eder, yani "Merhaba" string'ini verir.
# print(deneme[1]) # deneme[1] ifadesi, deneme listesinin ikinci elemanını temsil eder, yani "Dünya" string'ini verir.

