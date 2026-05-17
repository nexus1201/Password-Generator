#Password Generator Project
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n")) 
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

#Eazy Level - Order not randomised:
#e.g. 4 letter, 2 symbol, 2 number = JduE&!91


#Hard Level - Order of characters randomised:
#e.g. 4 letter, 2 symbol, 2 number = g^2jk8&P
letter0 = 0
symbol0 = 0
number0 = 0
letters_generated = ""
symbols_generated = ""
numbers_generated = ""
#letters generated
for letter in letters:
    letter0 = letter0 + 1
    if nr_letters >= letter0:
        random_letter = random.choice(letters)
        letters_generated = letters_generated + random_letter

#symbols generated
for symbol in symbols:
    symbol0 = symbol0 + 1
    if nr_symbols >= symbol0:
        random_symbol = random.choice(symbols)
        symbols_generated = symbols_generated + random_symbol

#numbers generated
for number in numbers:
    number0 = number0 + 1
    if nr_numbers >= number0:
        random_number = random.choice(numbers)
        numbers_generated = numbers_generated + random_number

password_generated = letters_generated + symbols_generated + numbers_generated
list_password = list(password_generated) #convert to list in order to shuffle
random.shuffle(list_password)
randomized_password = "".join(list_password) #convert to str
print(f"Your new password is {randomized_password}")





        

    

    