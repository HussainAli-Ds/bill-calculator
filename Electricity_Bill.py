from colorama import init,Fore,Back,Style
init(autoreset=True)
print("______________________________________________________________")
print(Fore.RED + Back.YELLOW + Style.BRIGHT + "               |Welcome! to Bill calculator|                  ")
print("______________________________________________________________")
units_consumed = int(input(Fore.CYAN + Back.BLACK + "Enter Total Units: "))
if(units_consumed<=300):
    print(Fore.BLUE + Back.BLACK + "Cost of single Unit is = 2\\Rs")
    print(Fore.GREEN + Back.BLACK + "Line Rent = 150\\Rs")
    bill = (2*units_consumed) + 150
    print(Fore.BLUE + Back.BLACK + f"Your Total Bill = {bill}\\Rs")
    print(Fore.GREEN + Back.BLACK + f"Surcharges = no surcharges")
    if(bill>2000):
        surcharge = (bill*5)/100
        print(Fore.GREEN + Back.BLACK + f"Surcharge is = {surcharge}\\Rs")
        bill = bill + surcharge
        print(Fore.LIGHTRED_EX + Back.BLACK + f"Your Total Bill after surcharges is equal to = {bill}\\Rs")
elif(units_consumed<=500):
    print(Fore.BLUE + Back.BLACK +"Cost of single Unit is = 5\\Rs")
    print(Fore.GREEN + Back.BLACK + "Line Rent = 150\\Rs")
    bill = 5*units_consumed + 150
    print(Fore.BLUE + Back.BLACK +f"Your Total Bill is = {bill}\\Rs")
    if(bill>2000):
        surcharge = (bill*5)/100
        print(Fore.GREEN + Back.BLACK + f"Surcharge is = {surcharge}\\Rs")
        bill = bill + surcharge
        print(Fore.LIGHTRED_EX + Back.BLACK + f"Your Total Bill after surcharges is equal to = {bill}\\Rs")
elif(units_consumed>500):
    print(Fore.BLUE + Back.BLACK +"Cost of single Unit is = 7\\Rs")
    print(Fore.GREEN + Back.BLACK + "Line Rent = 150\\Rs")
    bill = 7*units_consumed + 150
    print(Fore.BLUE + Back.BLACK + f"Your Total Bill is = {bill}\\Rs")
    if(bill>2000):
        surcharge = (bill*5)/100
        print(Fore.GREEN + Back.BLACK + f"Surcharge is = {surcharge}\\Rs")
        bill = bill + surcharge
        print(Fore.LIGHTRED_EX + Back.BLACK + f"Your Total Bill after surcharges is equal to = {bill}\\Rs")
from datetime import datetime
print(Fore.CYAN + f"Bill Generated On: {datetime.now().strftime('%d-%m-%Y %I:%M %p')}")
print("______________________________________________________________")
print(Fore.RED + Back.YELLOW + Style.BRIGHT + "               |Thanks! For Using our Program|                ")
print("______________________________________________________________")