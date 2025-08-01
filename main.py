from ai import call_gpt
# Configuration constants
MAX_QUESTIONS = 20  # Maximum number of total questions
MIN_QUESTIONS_BEFORE_GUESS = 7  # Number of questions before first guess is allowed
MAX_GUESSES = 3  # Optional limit 

def get_yes_no_input(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ['yes', 'no', 'quit']:
            return answer
        print("Please answer only with 'yes' or 'no'. Type 'quit' to exit.")

def ask_question(history):
    prompt = f"""
You are a smart AI in a guessing game. Your task is to figure out what the user is thinking by asking clever YES/NO questions.

RULES:
- Do NOT guess yet.
- Ask specific, deductive yes/no questions only.
- Use reasoning based on the prior Q&A history.

Conversation so far:
{history}

Ask your next question:
"""
    return call_gpt(prompt).strip()

def make_guess(history):
    prompt = f"""
You are a guessing AI. Based on the conversation below, make the best possible specific guess (e.g. 'Is it a giraffe?').

Be confident. Don’t repeat prior guesses.

Conversation so far:
{history}

Your guess:
"""
    return call_gpt(prompt).strip()

def main():
    print("Think of anything... I will try to guess it by asking yes/no questions!")
    print("Please answer only with 'yes' or 'no'. Type 'quit' to exit.\n")

    history = ""  
    question_count = 0
    guess_count = 0

    while question_count < MAX_QUESTIONS:
        if question_count >= MIN_QUESTIONS_BEFORE_GUESS and guess_count < MAX_GUESSES:
            guess = make_guess(history)
            print(f"\n🤔 Guess: {guess}")
            response = get_yes_no_input("(yes/no): ")
            if response == 'quit':
                break
            if response == 'yes':
                print("🎉 Yay! I guessed it!")
                return
            else:
                history += f"Guess: {guess}\nAnswer: no\n"
                guess_count += 1
                print("Okay, let me try again.\n")
                continue

        question = ask_question(history)
        question_count += 1
        print(f"Question {question_count}: {question}")
        answer = get_yes_no_input("(yes/no): ")
        if answer == 'quit':
            break
        history += f"Q: {question}\nA: {answer}\n"

    print("😞 I couldn't guess it within 10 tries. Maybe next time!")

if __name__ == "__main__":
    main()
