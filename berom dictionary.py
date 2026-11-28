# Abel peret lucas BHU/26/04/13/0025
# using key : value pairs
berom_dictionary = {
    "come" : "vei",
    "go" : "ke", 
    "eat" : "re",
    "stay" : "sangal",
    "water" : "nshi",
    "food" : "pye",
    "clothes" : "ndok",
    "sleep" : "wonvwa",
    "jump" : "calak",
    "dance" : "ree",
    "play" : "jogo",
    "write" : "jek",
    "read" : "baha",
    "fool" : "ton",
    "book" : "bwok basa",
    "house" : "lo",
    "mother" : "dere",
    "father" : "dara",
    "sister" : "gwa hong",
    "brother" : "gwa wen",
    }
print(berom_dictionary) 

print(berom_dictionary) 
word= input ("enter a word: ").lower()
if word not in berom_dictionary:
    print(f"sorry, we dont have {word} in the dictionary")
else:
    print(berom_dictionary[word])