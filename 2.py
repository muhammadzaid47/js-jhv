class Flashcard:
    def __init__(self, word, meaning):
        self.word = word
        self.meaning = meaning
    def __str__(self):
        # This will return string
        return self.word + " " + self.meaning

flash = []
print("welcome Flashcard application")
# The following loop will be repeated until
# user stops to add the Flashcards
while (True):
    word = input("enter name you want to add in Flashcard ")
    meaning = input("enter the meaning of the word ")
    flash.append(Flashcard(word, meaning))
    option = input("enter n, if you want to add another flashcard otherwise enter 1")
    if (option == "1"):
        break
    print("\nYourflashcards")
    for i in flash:
        print(">",i)