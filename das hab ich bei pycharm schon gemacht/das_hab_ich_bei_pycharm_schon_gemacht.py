Pfad = open("C:/Users/selma/Desktop/Namen.txt", "a+")
name = input("Wie Heißt du").capitalize()
Pfad.seek(0)
if name in Pfad.read():
    print(f"Hi {name}")
    exit()
else:
    neu = input(f"Name Stimmt nicht überein, Soll er übernommen werden?(ja/Nein)").capitalize()
if neu == "Ja":
    Pfad.write("\n" + name)
    Pfad.close()
    print("Ausgeführt")
else:
    print("Ade!!")
