magazine="panamacanal"
note="man"

#ransom note
#not a ransom note

for ch in note:
    if ch not in magazine:
        print("not a ransom note")
        break
else:
        print("ransom note")

print("=======================or=======================")
magazine_set=set(magazine)
note_set = set(note)
print(note_set.issubset(magazine_set))