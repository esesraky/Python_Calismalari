
def su_hesapla(kilo):
    e_hesapla = kilo*0.04
    k_hesapla = kilo*0.03

    cinsiyet = input("Cinsiyetinizi giriniz (E/K): ").lower()

    if cinsiyet == "e":
        print(e_hesapla, "litre su içmelisiniz.")
    
    elif not cinsiyet:
        print("Lütfen cinsiyetinizi giriniz.")
    
    elif cinsiyet == "k":
        print(k_hesapla, "litre su içmelisiniz.")

kilo_al = int(input("Kilonuzu giriniz: "))
    
su_hesapla(kilo_al)
