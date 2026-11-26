import random
import time
import os

oyuncu = {"Para":10, "Çarpan":2 ,"Koruma":0,"Kısmi Çekim":0,"Röntgen":0}




def store():
    while True:
        print(f"Paraniz: {oyuncu['Para']}")
        print("Magazaya Hos Geldiniz!!")
        print("1-Koruma (1000 Altin)")
        print("2-Çarpan Yukseltme (1000 Altin)")
        print("3-Kısmi Çekim (1000 Altin)")
        print("4-Röntgen (1000 Altin)")
        print("5-Gizemli Kutu (5000 Altin)")
        y = input("\nSeçmek istediginiz eşyanin sayi numarasini giriniz veya çıkmak için exit yaziniz\n")
        os.system("clear")

        if y == "1" and oyuncu["Para"] >= 1000:
            oyuncu["Koruma"] += 1
            oyuncu["Para"] -= 1000
            print("Koruma Satin Alindi")

        elif y == "2" and oyuncu["Para"] >= 1000:
            oyuncu["Çarpan"] *= 2
            oyuncu["Para"] -= 1000
            print("Çarpan Yukseltildi")

        elif y == "3" and oyuncu["Para"] >= 1000:
            oyuncu["Kısmi Çekim"] += 1
            oyuncu["Para"] -= 1000
            print("Kısmi Çekim Satın Alindi")

        elif y == "4" and oyuncu["Para"] >= 1000:
            oyuncu["Röntgen"] += 1
            oyuncu["Para"] -= 1000
            print("Röntgen Satın Alindi")

        elif y == "5" and oyuncu["Para"] >= 5000:
            oyuncu["Para"] -= 5000
            i = random.randint(1, 50)
            if i == 27:
                print("Oooooooooooooo")
                time.sleep(2)
                oyuncu["Çarpan"] *= 20
                print("Çarpan 20x Arttirildi")
                input("Devam etmek icin entera basiniz\n")
                os.system("clear")
            elif i == 19:
                print("Oooooooooooooo")
                time.sleep(2)
                os.system("clear")
                oyuncu["Koruma"] += 10
                print("+10 Koruma Hesabiniza Eklendi")
                input("Devam etmek icin entera basiniz\n")
                os.system("clear")
            else:
                print("Ooooooooooooooo")
                time.sleep(2)
                os.system("clear")
                print("Kutu Boş Cikti")
                input("Devam etmek icin entera basiniz\n")
                os.system("clear")

        elif y == "exit":
            break


    print("------------Eşyaların-------------")
    print(f"Koruma: {oyuncu['Koruma']}")
    print(f"Kısmi Çekim: {oyuncu['Kısmi Çekim']}")
    print(f"Röntgen: {oyuncu['Röntgen']}")
    print(f"Çarpan: {oyuncu['Çarpan']}")
    input("Devam etmek icin entera basiniz\n")
    os.system("clear")


def tur():
    sayilar = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,11]

    while True:
        sans = random.choice(sayilar)
        sayilar.remove(sans)

        if len(sayilar) == 1:
            print("Kazandiniz")
            oyuncu["Para"] *= oyuncu["Çarpan"]
            oyuncu["Çarpan"] = 2
            input("Devam etmek icin entera basiniz")
            os.system("clear")
            return

        if oyuncu["Röntgen"] > 0:
            z = 11 - len(sayilar)
            oyuncu["Röntgen"] -= 1
            print(f"Risk oranı: 11/{z}")

        if sans != 5:
            oyuncu["Çarpan"] *= 1.5
            print("Güvendesiniz")
            print("Çarpan 1.5x e ARTTI!!")
            print(f"Anlık Çarpaniniz {oyuncu['Çarpan']}")
            while True:
                x =input("Devam Etmek İstiyormusunuz\n")

                if x == "yes":
                    os.system("clear")
                    break
                    
                elif x == "no":
                    if len(sayilar)==10:
                        os.system("clear")
                        oyuncu["Çarpan"]=2
                        input("Devam etmek icin entera basiniz\n")
                        os.system("clear")
                        return
                    os.system("clear")
                    oyuncu["Para"] *= oyuncu["Çarpan"]
                    oyuncu["Çarpan"] = 2
                    input("Devam etmek icin entera basiniz\n")
                    print(f"Paraniz: {oyuncu['Para']}")
                    os.system("clear")
                    return
                else:
                    print("Geçersiz giris")

        elif sans == 5:
            if oyuncu["Koruma"] > 0:
                oyuncu["Koruma"] -=1 
                print("Kalkan Sizi Bu Turda Korudu")
                continue
            elif oyuncu["Kısmi Çekim"] >= 1:
                oyuncu["Kısmi Çekim"] -= 1
                oyuncu["Para"] //= 2
                return
            else:
                print("Kaybettiniz")
                if len(sayilar)==10:
                    os.system("clear")
                    break
                elif len(sayilar)<10:    
                 oyuncu["Çarpan"]=2
                 oyuncu["Para"]/=10
                 input("Devam etmek için entera basiniz\n")
                 os.system("clear")
                 return


print("--------ÇARPAN RULETİNE HOŞ GELDİNİZ------------")
input("\nDevam etmek icin entera basiniz\n")
os.system("clear")

while True:
    tur()
    store()
    
