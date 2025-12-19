#eng_to_yoruba.py

#20 English 'n Yoruba entries
EN_YORUBA ={
    "hello": "barka",
    "goodbye":"odo",
    "thank yoy":"ese",
    "please":"jo",
    "friend":"ore",
    "family":"egbon",
    "food":"ounje",
    "water":"omi",
    "yes":"iyin",
    "no":"ke",
    "book":"iwe",
    "car":"oko",
    "sun":"oru",
    "moon":"osu",
    "house":"ile",
    "school":"ile-eko",
    "market":"oja",
    "money":"owo",
    "child":"omo",
    "woman":"obinrin",
}

def translate(word: str)-> str:
    """Return Yoruba translation or a fallback message."""
    return EN_YORUBA.get(word.lower(), "Not found - try another word")

def main(_name_=None):
    print("English 'n Yoruba Translator (type 'q' to quit)")
    while True:
        user = input("\nEnter an English word: ").strip()
        if user.lower() == "q":
            print("O dabo! (Goodbye)")
            break
        print(f"Yoruba: {translate(user)}")

if __name__ == "_main_":
    main()









