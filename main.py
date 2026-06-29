print("Matthias AI startet...")

while True:
    user = input("Matthias > ")

    if user.lower() == "exit":
        print("Matthias AI wird beendet.")
        break

    print(f"Matthias, du hast gesagt: {user}")
