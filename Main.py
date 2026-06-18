#This Code Shows That input you entered is alphabet or not
char = input(" Pls Enter a character,Must not contain 1234567890-=[];'/?.>,<|\}_+*/{: ")
if char.isalpha():
    print(f"{char} is an alphabet.")
else:
    print(f"{char} is not an alphabet.")