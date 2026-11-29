# Anyor Mercy Sewuese BHU/26/04/05/0083
# using key : value pairs
tarok_dictionary = {
    "come": "Ba",
    "go": "Ga",
    "eat": "Ri",
    "stay": "Le",
    "water": "nde`ng",
    "food": "iyam-nr",
    "cloth": "ilukw`an",
    "sleep": "R`a",
    "jump": "Lang",
    "Dance": "Gb`ap",
    "Play": "Nsal",
    "Write": "Vang",
    "Read": "Karang",
    "Fool": "Perek",
    "Book": "Ipir",
    "House" : "nzhi",
    "Mother" : "Nnag",
    "Father": "Uda",
    "Sister" : "Ucar-a yang",
    "Brother": "Urom-a yang"
}
print(tarok_dictionary)
word = input("Enter an word: ").lower()
if word not in tarok_dictionary:
    print(f"sorry, we dont have {word} in the dictionary")
else:
    print(tarok_dictionary [word]) 
