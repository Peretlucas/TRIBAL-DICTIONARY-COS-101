# Jeremy Alexander Dangiwa BHU/26/04/05/0130
# using key : value pairs
hausa_dictionary = {
    "come": "zo",
    "go": "je",
    "eat": "ci",
    "stay": "zauna",
    "water": "ruwa",
    "food": "abinci",
    "clothes": "tufafi",
    "sleep": "barci",
    "jump": "tsalle",
    "dance": "rawa",
    "play": "wasa",
    "write": "rubuta",
    "read": "karanta",
    "fool": "wawa",
    "book": "littafi",
    "house": "gida",
    "mother": "uwa",
    "father": "uba",
    "sister": "yar uwa",
    "brother": "dan uwa",
}

print(hausa_dictionary)

word = input("Enter a word: ").lower()

if word not in hausa_dictionary:
    print(f"sorry, we dont have {word} in the dictionary")
else:
    print(hausa_dictionary[word])
