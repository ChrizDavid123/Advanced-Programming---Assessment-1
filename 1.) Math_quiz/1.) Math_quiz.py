import random 

# Asks the user which difficulty level they want to choose
def displayMenu():
    print('===== MATH QUIZ =====')
    print('DIFFICULTY LEVEL:')
    print('1. EASY\n2. MODERATE\n3. ADVANCED')
    while True:
        choose = input('\nSelect difficulty level (1-3): ')
        if choose in ('1', '2', '3'):
            return int (choose)
        else:
            print('⚠️ Invalid response, please select a valid number from 1 to 3...')

# Activates the difficulty level depending on what the user picked         
def randomInt(difficulty):
    if difficulty == 1: 
        return random.randint(1, 9)
    elif difficulty == 2: 
        return random.randint(10, 99)
    elif difficulty == 3:
        return random.randint(1000, 9999)
        
# chooses whether to ask an addition or subtraction question
def decideOperation():
    return random.choice(['+', '-'])

# displaying the problem
def displayProblem(num1, operation, num2):
    while True:
        try: 
            answer = int(input(f"{num1} {operation} {num2} = "))
            return answer
        except ValueError:
            print('Please enter a valid number')

# points system
def isCorrect(user_answer, correct_answer, attempt):    
    if user_answer == correct_answer:
        if attempt == 1:
            print('✅ Correct! (+10 points)\n')
            return 10
        else:
            print('✅ Correct on the second try! (+5 points)\n')
            return 5
    else: 
        if attempt == 1:
            print('❌ Wrong! Please try again')
        else:
            print(f'❌ Wrong again! the correct answer is {correct_answer}\n')
    return 0

# calculates the total scores and grades the user
def displayResults(score):
    print('====== QUIZ RESULTS ======')
    print(f'Total score: {score}/100')
    if score >= 90: 
        rank = 'A+'
    elif score >= 80:
        rank = 'A'
    elif score >= 70:
        rank = 'B'
    elif score >= 60:
        rank = 'C'
    elif score >= 50:
        rank = 'D'
    else:
        rank = 'F'
    print(f'Rank: {rank}\n')

# main backbone of the program
def playQuiz():
    difficulty = displayMenu()
    score = 0 

    for i in range(1,11):
        print(f'Question {i}/10')
        num1 = randomInt(difficulty)
        num2 = randomInt(difficulty)
        operation = decideOperation()

        correct_answer = num1 + num2 if operation == '+' else num1 - num2

        user_answer = displayProblem(num1, operation, num2)
        points = isCorrect(user_answer, correct_answer, 1)
        if points == 0:
            user_answer = displayProblem(num1, operation, num2)
            points = isCorrect(user_answer, correct_answer, 2)

        score += points 

    displayResults(score)

# Asks the user if they want to play again
def main():
    while True:
        playQuiz()
        again = input("Would you like to take the quiz again? ").strip().lower()
        if again in ('y', 'yes'):
            continue
        elif again in ('n', 'no'):
            print('Thank you for participating! Goodbye...')
            return
        else:
            print('Please type "y" or "n".')
if __name__ == '__main__':
    main()
