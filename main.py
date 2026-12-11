word = ""

def getWord(): 
    word = input("Syötä sana: ")

def remVowels(word):
    vowels = "aeiouy"
    for i in len(word): 
        if word[i].lower() in vowels: 
            word[i] = ""
        
    

    