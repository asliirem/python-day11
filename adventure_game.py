import random

# Oyuncu durumu (state)
health = 100
inventory = []

print("🌟 Macera Oyununa Hoş Geldin 🌟")

while True:
    print("\nNe yapmak istiyorsun?")
    print("1 - Ormana gir")
    print("2 - Köye dön")
    print("3 - Envanteri kontrol et")
    print("4 - Oyundan çık")

    choice = input("Seçimin: ")

    # ORMAN
    if choice == "1":
        print("\n🌲 Ormana girdin...")
        event = random.choice(["kurt", "hazine", "hicbirsey"])

        if event == "kurt":
            print("🐺 Bir kurt saldırdı!")
            damage = random.randint(10, 30)
            health -= damage
            print(f"{damage} hasar aldın. Canın: {health}")

            if health <= 0:
                print("💀 Hayatını kaybettin. Oyun bitti.")
                break

        elif event == "hazine":
            print("💎 Bir hazine buldun!")
            inventory.append("Altın")
            print("Envanterine Altın eklendi.")

        else:
            print("🍃 Ormanda sessiz bir yürüyüş yaptın.")

    # KÖY
    elif choice == "2":
        print("\n🏠 Köye döndün.")
        print("1 - Dinlen")
        print("2 - Bilgeyle konuş")

        village_choice = input("Seçimin: ")

        if village_choice == "1":
            health = min(100, health + 20)
            print(f"😌 Dinlendin. Canın: {health}")

        elif village_choice == "2":
            print("🧙‍♂️ Bilge dedi ki:")
            print("'Küçük adımlar büyük yolculuklar yaratır.'")

        else:
            print("❌ Geçersiz seçim.")

    # ENVANTER
    elif choice == "3":
        print("\n🎒 Envanterin:")
        if inventory:
            for item in inventory:
                print("- " + item)
        else:
            print("Envanter boş.")

        print(f"❤️ Can: {health}")

    # ÇIKIŞ
    elif choice == "4":
        print("👋 Oyundan çıkılıyor. Görüşürüz!")
        break

    else:
        print("❌ Geçersiz seçim, tekrar dene.")
