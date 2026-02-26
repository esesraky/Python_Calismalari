# Sözlükler
# Sözlükler, anahtar-değer çiftlerini depolayan veri yapılarıdır. Anahtarlar benzersizdir ve değerlerle ilişkilendirilir. 
# Sözlükler, süslü parantez {} kullanılarak tanımlanır ve anahtar-değer çiftleri iki nokta (:) ile ayrılır. Sözlükler, veri depolamak ve erişmek için kullanılır.
# Sözlükler, sırasızdır ve değiştirilebilirler. Sözlüklerde anahtarlar genellikle string türünde olur, ancak diğer veri türleri de kullanılabilir.


sözlük = {"Apple": "Elma", "Banana": "Muz", "Orange": "Portakal"}
print(sözlük["Apple"])  # Elma
print(len(sözlük))  # 3

for anahtar,değer in sözlük.items(): # items() metodu, sözlükteki anahtar-değer çiftlerini döndürür. Bu sayede, her bir anahtar ve değer üzerinde işlem yapabiliriz.
    print(anahtar, değer)

süper_lig = {"Fenerbahçe": 28, "Galatasaray": 22, "Beşiktaş": 21}

# takım = input("Puanını öğrenmek istediğiniz takımı girin: ").capitalize() # capitalize() metodu, kullanıcının girdiği takım adının ilk harfini büyük yapar. 

# print(takım,":",süper_lig.get(takım,"Bu takım Süper Lig'de yer almıyor.")) # get() metodu, sözlükte belirtilen anahtara karşılık gelen değeri döndürür. 
# #Eğer anahtar sözlükte bulunmazsa, varsayılan olarak sağlanan değeri döndürür. Bu sayede, kullanıcıdan alınan takım adının sözlükte olup olmadığını kontrol edebiliriz.
# # İf else kullanmadan, get() metodu sayesinde sözlükte olmayan bir takım adı girildiğinde kullanıcıya uygun bir mesaj gösterebiliriz.

# takım_ekle = input("Lütfen eklenecek yakımı girin: ").capitalize()
# puan_ekle = int(input("Lütfen eklemek istediğiniz puanı girin: "))

# süper_lig.setdefault(takım_ekle, puan_ekle) # setdefault() metodu, sözlüğe yeni bir anahtar-değer çifti ekler.
# # Eğer belirtilen anahtar zaten sözlükte varsa, mevcut değeri döndürür ve sözlüğe herhangi bir değişiklik yapmaz.

# for i,j in süper_lig.items():
#     print(i,":",j)
    
# süper_lig.pop("Galatasaray") # pop() metodu, belirtilen anahtara karşılık gelen değeri sözlükten kaldırır ve döndürür.
# print(süper_lig)

while True:
    takım_ekle = input("Lütfen eklenecek takımı girin: ").capitalize()
    puan_ekle = int(input("Lütfen eklemek istediğiniz puanı girin: "))
    süper_lig.setdefault(takım_ekle, puan_ekle)

    for i,j in süper_lig.items():
        print(i,":",j)
    
    # devam = input("Başka bir takım eklemek istiyor musunuz? (E/H): ").upper()
    # if devam == "E":
    #     continue
    # elif devam == "H":
    #     break

    seçim = input("Çıkmak ister misiniz: (E/H): ").upper()
    if seçim == "E":
        print("Çıkış yapıldı")
        break
    else:
        pass # pass ifadesi, Python'da boş bir kod bloğu oluşturmak için kullanılır. Bu, bir koşulun veya döngünün içinde herhangi bir işlem yapılmayacağını belirtmek için kullanılır. 
    