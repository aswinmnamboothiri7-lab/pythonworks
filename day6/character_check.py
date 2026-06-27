character=input("enter character").lower()
match character:
    case'a'|'e'|'i'|'o'|'u':print ("vowel")
    case _:print("consonant")