# Welcome to the windows custom CLI template

# import everything here!
import os ,sys

# OPTIONAL! makes the text green
os.system("Color A")
os.system("cls")

# When it starts up it shows this!
print("==========================")
print("      CLI name here       ")
print("==========================")
print("                          ")
print("Type 'Help' to see a list of all commands" )

while True:
    raw = input("MyShell> ") # This text shows up next to whatevery command you are typing. Name it whatevery but makesure to have a space at the end.
    parts = raw.split()
    verb, *args = parts


    # Making the actual commands!
    if verb == "Help":
        print("Command 1 - command discription")
        print("Command 2 - command discription")
        print("Command 3 - command discription")
        print("Command 4 - command discription") # Put all your commands here so your users know what to do!

    elif verb == "Your command here": # this is the base for every command you will make. make sure the "elif" is alinged with "if".
        print("Type your code here when the command is ran")


    else:
      print("Unknown command: " + verb) # this will tell the user that the command they typed is not a command from your list. DO NOT TOUCH THIS


