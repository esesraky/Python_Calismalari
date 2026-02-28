#Listeler
#Listeler, birden fazla değeri tek bir değişkende saklamamıza olanak tanır. 
#Listeler, köşeli parantez [] içinde tanımlanır ve elemanlar virgülle ayrılır. Listeler, sıralıdır, değiştirilebilir ve tekrar eden elemanlara izin verir.
listeler = ["Ayşe", "Fatma", "Okul", "Ankara", 17] # listelerde indeks sıralaması 0'dan başlar. Yani Ayşe'nin indeksi 0, Fatma'nın indeksi 1, Okul'un indeksi 2, Ankara'nın indeksi 3 ve 17'nin indeksi 4'tür.
print(listeler)
print(listeler[0]) #Ayşe

listeler[0] = "Ali"
print(listeler) 
print(listeler[0:3]) #bu şekilde istediğimiz bir aralıktaki elemanları yazdırabiliriz. ['Ali', 'Fatma', 'okul']
print(listeler[2:]) #bu şekilde istediğimiz bir indexten başlayarak listenin sonuna kadar olan elemanları yazdırabiliriz. ['okul', 'Ankara', 17]
print(listeler[:3]) #bu şekilde istediğimiz bir indexe kadar olan elemanları yazdırabiliriz. ['Ali', 'Fatma', 'okul']
print(listeler[-1]) #bu şekilde listenin son elemanını yazdırabiliriz. 17

listeler.append("İstanbul") #append() metodu ile listeye yeni bir eleman ekleyebiliriz.
print(listeler) 
listeler.insert(1, "Mehmet") #insert() metodu ile istediğimiz bir indexe yeni bir eleman ekleyebiliriz.
print(listeler) 
listeler.remove("Okul") #remove() metodu ile listeden istediğimiz bir elemanı silebiliriz.
print(listeler) 
listeler.pop(1) #pop() metodu ile listeden istediğimiz bir indexteki elemanı silebiliriz.
print(listeler)
# listeler.sort() #sort() metodu ile liste elemanlarını sıralayabiliriz.
# print(listeler) #sort() metodu ile liste elemanlarını sıralayabiliriz. Ancak, listede hem string hem de integer türünde elemanlar olduğu için bu kod hata verecektir. sort() metodu, aynı türdeki elemanları sıralayabilir, ancak farklı türdeki elemanları sıralayamaz.
# listeler.reverse() #reverse() metodu ile liste elemanlarının sıralamasını tersine çevirebiliriz.
# print(listeler) #reverse() metodu ile liste elemanlarının sıralamasını tersine çevirebiliriz. Ancak, listede hem string hem de integer türünde elemanlar olduğu için bu kod hata verecektir. reverse() metodu, aynı türdeki elemanları sıralayabilir, ancak farklı türdeki elemanları sıralayamaz.

newlist = listeler.copy() #copy() metodu ile bir listenin kopyasını oluşturabiliriz.
print("newlist:", newlist) #Bu şekilde, newlist değişkeni listeler değişkeninin bir kopyası olacaktır. Yani, newlist değişkeninde yapılan değişiklikler listeler değişkenini etkilemeyecektir.
newlist.remove(17)
newlist.sort()
print("newlist:", newlist)
newlist.reverse()
print("newlist:", newlist)
newlist.clear() #clear() metodu ile bir listenin tüm elemanlarını silebiliriz.
print("newlist:", newlist) 


#Demetler
#Demetler, birden fazla değeri tek bir değişkende saklamamıza olanak tanır. 
#Demetler, parantez () içinde tanımlanır ve elemanlar virgülle ayrılır. Demetler, sıralıdır, ancak değiştirilemez ve tekrar eden elemanlara izin verir.
demetler = ("Ayşe", "Fatma", "Okul", "Ankara", 17) # demetlerde indeks sıralaması 0'dan başlar. Yani Ayşe'nin indeksi 0, Fatma'nın indeksi 1, Okul'un indeksi 2, Ankara'nın indeksi 3 ve 17'nin indeksi 4'tür.
print(demetler)
print(demetler[0]) #Ayşe
#demetler[0] = "Ali" #demetler değiştirilemez olduğu için bu kod hata verecektir.
print(demetler[0:3]) #bu şekilde istediğimiz bir aralıktaki elemanları yazdırabiliriz. ('Ayşe', 'Fatma', 'Okul')
#demetler.append("İstanbul") #append() metodu ile demete yeni bir eleman ekleyemeyiz çünkü demetler değiştirilemezdir.
#demetler.insert(1, "Mehmet") #insert() metodu ile istediğimiz bir indexe yeni bir eleman ekleyemeyiz çünkü demetler değiştirilemezdir.
#demetler.remove("Okul") #remove() metodu ile demetten istediğimiz bir elemanı silemeyiz çünkü demetler değiştirilemezdir.
#demetler.pop(1) #pop() metodu ile demetten istediğimiz bir indexteki elemanı silemeyiz çünkü demetler değiştirilemezdir.
#demetler.sort() #sort() metodu ile demet elemanlarını sıralayamayız çünkü demetler değiştirilemezdir.
#demetler.reverse() #reverse() metodu ile demet elemanlarının sıralamasını tersine çeviremeyiz çünkü demetler değiştirilemezdir.

#*************
# çoklu komut satırı için klavyeden ctrl + k + c tuşlarına basarak seçili satırları yorum satırı haline getirebiliriz. 
# ctrl + k + u tuşlarına basarak seçili satırların yorum satırı haline getirilmesini kaldırabiliriz. 
# ctrl ö ile iki işlem birden yapılabilir.
#*************
