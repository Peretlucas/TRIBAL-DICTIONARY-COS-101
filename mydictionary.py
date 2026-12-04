from tkinter import Entry, Label, Tk, Button, StringVar 
from tkinter.ttk import Combobox 
window= Tk()
window.title("berom dictionary")
window.geometry("500x250")

# Heading for dropdown 
Label(window, text="select Language").pack()

# Dropdown for language  
languages = ["Berom", "Tarok", "Igbo", "Urhobo", "Hausa"]
language_choice = Combobox(window, values=languages)
language_choice.set("Berom")
language_choice.pack()

Label(window, text="Type word here").pack()
entry =Entry(window)
entry.pack()

result = StringVar()
result_label = Label(window, textvariable=result)
result_label.pack()  
# All 5 Dictionaries Inside One 
all_dictionaries= {
    "berom": {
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
    },
    "Tarok": {    
    "come" : "Ba",
    "go" : "Ga", 
    "eat" : "Ri",
    "stay" : "Le",
    "water" : "nde'ng",
    "food" : "iyam-nr",
    "clothes" : "ilukw'an",
    "sleep" : "R'a",
    "jump" : "Lang",
    "dance" : "Gb'ap",
    "play" : "Nsaig",
    "write" : "Vang",
    "read" : "Karang",
    "fool" : "perek",
    "book" : "Ipir",
    "house" : "nzhi",
    "mother" : "Nnag",
    "father" : "Uda",
    "sister" : "Ucar-a yang",
    "brother" : "Urom-a yang",
    },
    "Igbo": {
    "come" : "bia",
    "go" : "gaa", 
    "eat" : "rie",
    "stay" : "noro",
    "water" : "mmiri",
    "food" : "nri",
    "clothes" : "uwe",
    "sleep" : "rahu ura",
    "jump" : "wulie",
    "dance" : "gbaa egwu",
    "play" : "gwua egwu",
    "write" : "dee",
    "read" : "guo",
    "fool" : "onye nzuzu",
    "book" : "akwukwo",
    "house" : "ulo",
    "mother" : "nne",
    "father" : "nna",
    "sister" : "nwanna nwaanyi",
    "brother" : "nwanna nwoke",
    },
    "Hausa": {   
    "come" : "zo",
    "go" : "tafi", 
    "eat" : "ci",
    "stay" : "zauna",
    "water" : "ruwa",
    "food" : "abinci",
    "clothes" : "tufafi",
    "sleep" : "barci",
    "jump" : "tsalle",
    "dance" : "raye",
    "play" : "yi wasa",
    "write" : "rubuta",
    "read" : "karanta",
    "fool" : "bako",
    "book" : "littafi",
    "house" : "gida",
    "mother" : "uwa",
    "father" : "uba",
    "sister" : "yar uwa",
    "brother" : "dan uwa",
    },
    "urhobo": {       
    "come" : "ye",
    "go" : "ye", 
    "eat" : "ri",
    "stay" : "se",
    "water" : "nshi",
    "food" : "ri",
    "clothes" : "vwe",
    "sleep" : "ovie",
    "jump" : "kparhe",
    "dance" : "jbe ughe",
    "play" : "se ughe",
    "write" : "kore",
    "read" : "se ebe",
    "fool" : "ogheghogho",
    "book" : "ebe]",
    "house" : "ogwa",
    "mother" : "oni",
    "father" : "osa",
    "sister" : "onen-oghele",
    "brother" : "omote-oghele",
    },
}
# Serach uses Dropdown 
def search_word(word):
    word = word.lower().strip()
    chosen = language_choice.get()
    dictionary = all_dictionaries[chosen]
    if word in dictionary:
        result.set(dictionary[word])
    else:
        result.set("sorry, word not available")
Button(window, text="translate", command=lambda: search_word(entry.get())).pack()
window.mainloop()          