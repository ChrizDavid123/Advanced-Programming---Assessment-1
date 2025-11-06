import random 

#creates an empty list called Jokes and opens the file given by the name 'filename'
def load_jokes(filename):
    jokes = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if '?' in line:
                    setup, punchline = line.split('?', 1)
                    jokes.append((setup.strip() + '?', punchline.strip()))
    except FileNotFoundError:
        print("Error: textjokes.txt not found ")
        return []
    return jokes

# prints a random joke to the user
def tell_joke(jokes):
    joke = random.choice(jokes)
    print('\nAlexa:', joke[0])
    input('Press "Enter" to hear the punchline...')
    print(f"\033[4mAlexa: {joke[1]}\033[0m\n")

# Load jokes from 'textjokes.txt' text file and asks the user if they want jokes or to quit the program 
def main():
    jokes = load_jokes('textjokes.txt')
    if not jokes:
        return
    
    while True:
        print("Alexa: Type 'Alexa tell me a joke' to hear a joke or type 'quit' to exit.")
        command = input("You: ").strip().lower()
        if command == 'alexa tell me a joke': 
            tell_joke(jokes)
        elif command == 'quit':
            print('\nAlexa: Are you sure you want to quit (yes/no)? ')
            confirm = input("You: ").strip().lower()
            if confirm == 'yes':
                print("\nAlexa: Have a great day!")
                break
            elif confirm == 'no':
                print('\nAlexa: Great! Lets continue!\n')
                continue
            else: 
                print('Alexa: Invalid Response... Please try again\n')
        else:
            print("Alexa: I didnt understand that. Try saying 'Alexa tell me a joke'.\n")

# starts the program
if __name__ == "__main__":
    main()

