#Slicing:Extracting a portion from sequence.
#Slicing has 3 parameters,Start,Stop & Step.

#If start isnt mentioned it starts from 0.
#If end isnt mentioned it prints till end.
#If start & stop isnt mentioned,it prints the exact copy of the sequence.

text = "python programming"
    #   012345678911234567
                # 0
portion = text[10:15]
portion = text[:15]
portion = text[2:]
portion = text[:]
reversed_string= text[::-1] #Prints the reversed text.
print(reversed_string)