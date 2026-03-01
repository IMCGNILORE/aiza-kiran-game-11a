import random
import time

print("⚡ Welcome to the Speed Math Quiz! ⚡")
print("You have 30 seconds to answer as many questions as you can!")
print("Let's begin!\n")

score = 0
start_time = time.time()  # start timer

while True:
    # Check if 30 seconds are over
    if time.time() - start_time > 30:
        break

    # Make a random math question
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)
    operator = random.choice(['+', '-'])

    # Calculate the correct answer
    if operator == '+':
        correct_answer = num1 + num2
    else:
        correct_answer = num1 - num2

    # Ask the question
    print(f"What is {num1} {operator} {num2}?")
    try:
        answer = int(input("Your answer: "))
        if answer == correct_answer:
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong! The correct answer is {correct_answer}\n")
    except:
        print("Please enter a number!\n")

# Show final score
print("⏰ Time's up!")
print(f"Your final score is: {score}")
print("🎉 Great job! Keep practicing!")