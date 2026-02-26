#While Döngüsü
# while döngüsü, belirli bir koşul sağlandığı sürece tekrarlanması gereken işlemler için kullanılır.

sayi=1
while sayi<=10:
    print(sayi)
    sayi+=1

#For Döngüsü
# for döngüsü, belirli bir sayıda tekrarlanması gereken işlemler için kullanılır. 
# Genellikle bir koleksiyonun elemanları üzerinde gezinmek veya belirli bir aralıkta sayıları işlemek için tercih edilir.

liste = ["elma", "armut", "muz", "çilek"]
for meyve in liste:
    print(meyve)    


for i in range(1, 15): # range() fonksiyonu, belirli bir aralıkta sayılar üretmek için kullanılır.
    print(i)

deneme = "Python programlama dili"
for harf in deneme:
    print(harf)