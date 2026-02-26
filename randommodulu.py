#Random modülü pythonda gömülü bir modüldür.

import random

print(dir(random)) #random modülünün içindeki fonksiyonları gösterir.

a= random.random() #0 ile 1 arasında rastgele bir sayı üretir.
print(a)
print(round(a,2)) #a sayısını 2 ondalık basamağa yuvarlar.

b = random.uniform(1.5,2.5) #1.5 ile 2.5 arasında rastgele bir sayı üretir.
print(b)

c= random.randint(1,10) #1 ile 10 arasında rastgele bir tam sayı üretir.
print(c)

liste = ["elma", "armut", "muz", "çilek"]

d = random.choice(liste) #liste içinden rastgele bir eleman seçer.
print(d)

e = random.sample(liste,2) #liste içinden 2 tane rastgele eleman seçer.
print(e)

f = random.shuffle(liste) #liste içindeki elemanların sırasını rastgele değiştirir.
print(liste)



