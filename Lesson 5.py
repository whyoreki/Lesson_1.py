print("Hello, Welcome to Daylight Coffee!!!")

name = input("What is your name?\n")

#name and input functions means making a variable and making our robot remember it.


if name == "Ben":
    evil_status = input("Are you evil?\n")
    if evil_status == "Yes":
        print("You are not welcome here Ben!! Get out of here!!")
        exit()
    else:
        print("Oh! So you're a good Ben. You're Welcome here!")
else:
    print("Hello " + name + ", thank you so much for coming here today!\n\n\n")