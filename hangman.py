import random
import os

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


easy =["----------\n  |     |\n  O     |\n /|\\    |\n / \\    |\n==========",
    "----------\n  |     |\n  O     |\n /|\\    |\n /      |\n==========",
    "----------\n  |     |\n  O     |\n /|\\    |\n        |\n==========",
    "----------\n  |     |\n  O     |\n /|     |\n        |\n==========",
    "----------\n  |     |\n  O     |\n  |     |\n        |\n==========",
    "----------\n  |     |\n  O     |\n        |\n        |\n==========",
    "----------\n  |     |\n        |\n        |\n        |\n==========",
    "----------\n        |\n        |\n        |\n        |\n==========",
    "          \n        |\n        |\n        |\n        |\n==========",
    "          \n         \n         \n         \n         \n=========="]

medium = ["----------\n  |     |\n  O     |\n /|\\    |\n / \\    |\n==========",
    "----------\n  |     |\n  O     |\n /|\\    |\n /      |\n==========",
    "----------\n  |     |\n  O     |\n /|\\    |\n        |\n==========",
    "----------\n  |     |\n  O     |\n /|     |\n        |\n==========",
    "----------\n  |     |\n  O     |\n  |     |\n        |\n==========",
    "----------\n  |     |\n  O     |\n        |\n        |\n==========",
    "----------\n  |     |\n        |\n        |\n        |\n==========",
    "----------\n        |\n        |\n        |\n        |\n=========="]

hard = ["----------\n  |     |\n  O     |\n /|\\    |\n / \\    |\n==========",
    "----------\n  |     |\n  O     |\n /|\\    |\n        |\n==========",
    "----------\n  |     |\n  O     |\n  |     |\n        |\n==========",
    "----------\n  |     |\n  O     |\n        |\n        |\n==========",
    "----------\n  |     |\n        |\n        |\n        |\n=========="]

while True:
    level = input("Choose level in (a/b/c)\nWhich kind of difficulty level do you want\na. easy(9 lives)\nb. medium(7 lives)\nc. hard(4 lives)\n").lower().strip()
    clear_screen()
    if level not in ("a","b","c"):
        print("Choose level in (a/b/c)\n")
        continue
    words = ["jazz","abyss","queue","awkward","rhythm","vortex","phlegm","gnome","jinx","crypt","buffalo","gazebo","kayak","whiskey" ]
    word = random.choice(words)
    set_word = set(word)
    len_word = len(word)
    vowels = {'a','e','i','o','u'}
    if level == "a":
        num = 9
    elif level == "b":
        num = 7
    elif level == "c":
        num = 4
    clear_screen()
    guessed = set()
    no = set()
    win = False
    if level == "a":
        print(easy[-1])
    elif level == "b":
        print(medium[-1])
    elif level == "c":
        print(hard[-1])
    print(f"\nTotal Lives : {num}", "❤️ " * num, "\n")
    for ch in word:
        if ch in vowels:
            guessed.add(ch)
    while num>0:
        pos = num
        display = ""
        for ch in word:
            if ch in guessed:
                display += ch
            else:
                display += "_"
        char = input("guess the char : ").lower().strip()
        print("Word : "," ".join(display))
        if len(char)!=1 or not char.isalpha():
            print("Invalid input. Enter a single letter.\n")
            continue
        clear_screen()
        if level == "a":
            print(easy[pos-1])
        elif level == "b":
            print(medium[pos-1])
        elif level == "c":
            print(hard[pos-1])
        if char in word:
            if char in vowels:
                print(f"'{char}' is already given guess another one")
            elif char in guessed:
                print("Already guessed try another one")    
            else:
                guessed.add(char)
                print("✅ You guessed it right")
        elif char not in word:
            if char in no:
                print("Already guessed try another one")    
            else :
                no.add(char)
                num-=1
                print("❌ Oops! you guessed it wrong")
        print("\nWrong guesses : "," ".join(no))
        print(f"Lives left : {num}", "❤️ " * num, "\n")
        if set_word <= guessed:
                print(word,"\n🎉 Yayyyy! You won the game\n")
                num = 0
                win = True
                break
    if not win:
        print(f"\n💀 Game Over! The word was: '{word}' \n")

    again = input("Do you want to play again? (y/n): ").lower().strip()

    if again not in ('y', 'yes'):
        print("👋 Thanks for playing!")
        break
    clear_screen()