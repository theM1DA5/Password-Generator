import random 
import string 
letters = string.ascii_letters
symbols = "`!@#$%^&*()_+=-></"
numbers = "0123456789"
all = letters + numbers + symbols
while True:
    print ("choose an option:\n\t1)create a password\n\t2)Exit")
    choice = input("your choice: ")
    if choice == "1":
        length = int(input("Enter password length: "))
        password = "".join(random.sample(all, length))
        print (password)
    elif choice == "2":
        break
    else:
        print ("choice is wrong!")
