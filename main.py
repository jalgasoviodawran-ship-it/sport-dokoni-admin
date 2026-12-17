tovarlar = ["Velosiped", "Skeytbord", "Dubulǵa"]
bahalar = [120, 45, 20]

parol = "sport777"

u = 5 # Urinis

duris_pa = False

menyu = ["Ónimler", "Ónim qosıw", "Ónimdi óshiriw", "Shıǵıw"]


def admin_panel():
    global u, duris_pa

    while u > 0 and duris_pa == False:
        kiritilgen = input("Paroldi kirgiziń: ")
        if kiritilgen == parol:
            duris_pa = True
        else:
            u -= 1
            if u > 0:
                print(f"{u} u qaldı")

    if u == 0:
        print("Kiriw bloklandı")

    while duris_pa == True:
        print()
        for i in range(len(menyu)):
            print(f"{i + 1}. {menyu[i]}")

        tańlaw = input("Tańlań (1-4): ")

        if tańlaw == "1":
            if len(tovarlar) == 0:
                print("Dúkanda ónim joq")
            else:
                print("\n--- ÓNIMLER ---")
                for i in range(len(tovarlar)):
                    print(f"{tovarlar[i]} - ${bahalar[i]}")

        elif tańlaw == "2":
            at = input("Jańa ónim atı: ")
            if at in tovarlar:
                print("Bul ónim bar")
            else:
                try:
                    baha = int(input("Bahası (dollarda): "))
                except ValueError:
                    print("San kirgiziw shárt!")
                else:
                    tovarlar.append(at)
                    bahalar.append(baha)
                    print("Ónim qosıldı!")

        elif tańlaw == "3":
            if at in tovarlar:
                index = tovarlar.index(at)
                tovarlar.pop(index)
                bahalar.pop(index)
                print("Ónim óshirildi!")
            else:
                print("Bunday ónim joq")

        elif tańlaw == "4":
            duris_pa = False


admin_panel()
