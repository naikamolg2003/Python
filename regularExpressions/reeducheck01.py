import re

email = input("What's your email? ").strip()

if re.search(r".+@.+\.edu", email):
    print("Valid")
else:
    print("Invalid")

#r FOR RAW STRING LITERAL, SO THAT THE BACKSLASH IS TREATED AS A LITERAL CHARACTER AND NOT AS AN ESCAPE CHARACTER.