#Let's build a coffee shop !! We're going to build a coffee shop using some new Python Programming concepts.


#Let's build our robot Barista!!

print("Hello, Welcome to Daylight Coffee!!!")

name = input("What is your name?\n")

#name and input functions means making a variable and making our robot remember it.


if name == "Ben":
    evil_status = input("Are you evil?\n")
    if evil_status == "Yes":
        print("You're not welcome here Evil Ben! Get out!")
        exit()
    else:
        print("Oh, so you're a good Ben. You're Welcome here!!")
else:
    print("Hello " + name + ", thank you so much for coming here today!\n\n\n")



menu = "Black Coffee, Latte, Espresso, Cappuccino, Frappuccino"

print("So " + name+ " , what would you like to have from our menu? Here's what we're serving.\n" + menu)

order = input()

price = 8

quantity = input("How many coffees would you like?\n")

if order == "Frappuccino":
    price = 12
elif order == "Black Coffee":
    price = 5
if order == "Latte":
    whipping = input("Do you want whipped cream?\n")
    if whipping == "Yes":
        price = 11
    else:
        price = 7
elif order == "Espresso":
    price = 10
elif order == "Cappuccino":
    price = 10




total = price * int(quantity)

print("Thankyou for your order " + name + ", Your total will be $" + str(total))

print("We'll have your " + quantity + " " + order+ " ready for you in a moment!")
