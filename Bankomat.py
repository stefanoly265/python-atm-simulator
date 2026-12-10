import sys

pin = "1234"
attempts = 0
max_attempts = 3
balance = 1000  


while attempts < max_attempts:
    entering_pin = input("Unesi pin: ")
    attempts += 1

    if entering_pin == pin:
        print("Successfully entered!\n")
        break
    else:
        print("Wrong pin!")
        if attempts == max_attempts:
            print("Your account is blocked")
            sys.exit()


while True:
    print("-------------------")
    print("1. Withdraw money")
    print("2. Deposit money")
    print("3. Amount of money on account")
    print("4. Exit")
    print("-------------------")
    
    izbor = input("Izaberite opciju (1-4): ")
    
    if izbor == "1":
        iznos = float(input("Unesite iznos za podizanje: "))
        if iznos > balance:
            print("Nemate dovoljno novca na računu!")
        elif iznos <= 0:
            print("Nevalidan iznos!")
        else:
            balance -= iznos
            print(f"Uspješno ste podigli {iznos}. Novo stanje: {balance}")
            
    elif izbor == "2":
        iznos = float(input("Unesite iznos za uplatu: "))
        if iznos > 0:
            balance += iznos
            print(f"Uspješno ste uplatili {iznos}. Novo stanje: {balance}")
        else:
            print("Nevalidan iznos!")
            
    elif izbor == "3":
        print(f"Trenutno stanje na računu je: {balance}")
        
    elif izbor == "4":
        print("Hvala što ste koristili naš bankomat. Doviđenja!")
        break 
    else:
        print("Nepostojeća opcija! Molimo pokušajte ponovo.")
        
    print()  




    