# Datetime modülü, tarih ve saatle ilgili işlemleri gerçekleştirmek için kullanılan bir Python modülüdür. 

# import datetime

# print(dir(datetime)) # datetime modülünde bulunan fonksiyonları ve sınıfları listeler

from datetime import datetime # datetime modülünden sadece datetime sınıfını import eder
import locale # locale modülü, yerel ayarları yönetmek için kullanılan bir Python modülüdür.
locale.setlocale(locale.LC_ALL,"tr_TR") # locale ayarlarını varsayılan olarak ayarlar
#Türkçe olarak ayarlamak için "tr_TR.UTF-8" veya "tr_TR" gibi bir değer kullanabilirsiniz.


a = datetime.now()
print(a) # şu anki tarih ve saati verir

# a=a.year
# print(a) # şu anki yıl bilgisini verir

month=datetime.now().month 
print(month) # şu anki ay bilgisini verir

b=datetime.now().day
print(b) # şu anki gün bilgisini verir

tarih=datetime.strftime(a,"%B") # datetime nesnesini istediğimiz formatta stringe çevirir
print(tarih) # datetime nesnesini istediğimiz formatta string olarak verir

#"%a : Haftanın gününün kısa adını verir
# %A : Haftanın gününün tam adını verir
# %b : Ayın kısa adını verir
# %B : Ayın tam adını verir"
# %c : Yerel tarih ve saat bilgisini verir
# %Y : Yıl bilgisini verir
# %m : Ay bilgisini verir
# %d : Gün bilgisini verir
# %H : Saat bilgisini verir
# %M : Dakika bilgisini verir
# %S : Saniye bilgisini verir
#"%j : Yılın kaçıncı günü olduğunu verir"
