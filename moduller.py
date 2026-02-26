# Modüller
# Modüller, Python'da kodunuzu düzenlemek ve yeniden kullanmak için kullanılan dosyalardır. Bir modül, fonksiyonlar, sınıflar ve değişkenler içerebilir. 
# Modüller, kodunuzu daha okunabilir ve yönetilebilir hale getirir. 
# Oluşturulan başka python dosyaları modül olarak kullanılabilir. Modüller, import ifadesi kullanılarak içe aktarılır ve modülün içindeki fonksiyonlara, sınıflara ve değişkenlere erişim sağlanır.

import module_ek # module_ek adlı modülü içe aktarır

module_ek.toplama() # module_ek modülündeki toplama fonksiyonunu çağırır

import module_ek as tm # module_ek modülünü tm olarak içe aktarır. İsimlendirme, modülün adını kısaltarak kullanmayı sağlar.

tm.carpma()

from module_ek import yazı # module_ek modülünden sadece yazı fonksiyonunu içe aktarır
yazı()

# import edilecek dosyanın kaydedeilmiş olması gerekir. Aksi takdirde, import işlemi başarısız olur ve bir hata mesajı alınır.
