import random

print("🎮 Welcome to Hangman Game 🎮")

name = input("Enter Your Name: ")
print(f"\nHello {name}! Let's Play.")
print("💡 You can use ONE hint by typing 'hint'\n")

words = ["apple", "tiger", "python", "chair", "mango", "computer"]

secret_word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_attempts = 6
hint_used = False

while wrong_guesses < max_attempts:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Guessed Letters:", guessed_letters)
    print("Remaining Chances:", max_attempts - wrong_guesses)

    if "_" not in display_word:
        print(f"\n🏆 Congratulations {name}! You Won! 🎉")
        break

    guess = input("\nEnter a Letter (or type 'hint'): ").lower()

    if guess == "hint":
        if not hint_used:
            for letter in secret_word:
                if letter not in guessed_letters:
                    guessed_letters.append(letter)
                    print(f"💡 Hint Used! Revealed Letter: {letter}")
                    hint_used = True
                    break
        else:
            print("⚠️ You have already used your hint!")
        continue

    if len(guess) != 1:
        print("⚠️ Please enter only one letter!")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("✅ Correct Guess!")
    else:
        wrong_guesses += 1
        print("❌ Wrong Guess!")

        if wrong_guesses == 1:
            print(" O ")
        elif wrong_guesses == 2:
            print(" O \n | ")
        elif wrong_guesses == 3:
            print(" O \n/| ")
        elif wrong_guesses == 4:
            print(" O \n/|\\")
        elif wrong_guesses == 5:
            print(" O \n/|\\\n/ ")
        elif wrong_guesses == 6:
            print(" O \n/|\\\n/ \\")

if wrong_guesses == max_attempts:
    print(f"\n😢 Game Over {name}!")
    print("Correct Word Was:", secret_word)

print("\n🙏 Thank you for playing!")
