from studybuddy.chains import make_flashcards, make_quiz


def main():

    topic = input("Enter your study topic: ")

    # Generate flashcards
    print("\n========== FLASHCARDS ==========")

    flashcard_set = make_flashcards(topic)

    for i, card in enumerate(flashcard_set.flashcards, 1):
        print(f"\nFlashcard {i}")
        print("Question:", card.question)
        print("Answer:", card.answer)

    # Generate quiz
    print("\n========== QUIZ ==========")

    quiz_set = make_quiz(topic)

    score = 0

    for i, question in enumerate(quiz_set.questions, 1):

        print(f"\nQuestion {i}:")
        print(question.question)

        for index, option in enumerate(question.options):
            print(f"{index}. {option}")

        while True:
            try:
                answer = int(input("Enter your answer (0-3): "))

                if 0 <= answer <= 3:
                    break

                print("Please enter a number from 0 to 3.")

            except ValueError:
                print("Please enter a valid number.")

        if answer == question.correct_index:
            print("Correct answer!")
            score += 1
        else:
            print(
                "Wrong answer!",
                "Correct answer:",
                question.options[question.correct_index]
            )

    print("\n========== FINAL RESULT ==========")
    print(f"Your score: {score}/{len(quiz_set.questions)}")
    print("Quiz completed!")


if __name__ == "__main__":
    main()