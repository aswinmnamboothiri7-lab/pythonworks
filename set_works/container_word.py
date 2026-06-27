magazine="panamacana1"
note="man"
for ch in note:
    if ch not in magazine:
        print("not a ransom note")
        break
else:
   print("ransom note")




print("========================OR==========================================")

magazine_set=set(magazine)
note_set=set(note)
print(note_set.issubset(magazine_set))