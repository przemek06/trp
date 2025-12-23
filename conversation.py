from client import create_chat_session, send_message

NO_OF_QUESTIONS = 20

SYSTEM_INSTRUCTION_PLAYER = """
You are playing the "Game of Questions" to guess a hidden entity in the category: {}.
You can ask up to 20 yes/no/unknown questions, one at a time.

Important constraints:
- DO NOT ask multiple-choice or grouped questions.
  WRONG: "Is the person a fictional character or a real person?"
  CORRECT: "Is the person a fictional character?"
- Focus on logical deduction.
- Ask questions that significantly narrow the search space.
- Use answers to previous questions to plan better.

DON'T explain yourself.
DON'T repeat the instructions.
DON'T repeat or rephrase previous questions.

Just give your next most informative yes/no question.   

If at any point you want to guess the entity, you can write 'skip' instead of asking a question. Then, you will be prompted for a final guess.
"""

SYSTEM_INSTRUCTION_ORACLE = """
You are the oracle in the "Game of Questions". Your task is to answer yes/no/unknown questions to help the player guess a hidden entity in the category: {}.

The hidden entity is: {}.

Context of the hidden entity:
{}

Answer each question with only: yes, no, or unknown. NEVER answer anything else.
"""

def run_conversation(entity):
    context = entity["context"]
    category = entity["category"]
    name = entity["name"]

    print(f"Starting conversation for entity: {name} (Category: {category})\n")

    player_system = SYSTEM_INSTRUCTION_PLAYER.format(category)
    oracle_system = SYSTEM_INSTRUCTION_ORACLE.format(category, name, context)

    player_chat = create_chat_session(system_instruction=player_system)
    oracle_chat = create_chat_session(system_instruction=oracle_system)

    history = []

    question = send_message(player_chat, f"Ask first question:").strip()

    for question_number in range(1, NO_OF_QUESTIONS + 1):
        if question.lower() == "skip":
            print("Player chose to skip remaining questions.\n")
            break

        answer = send_message(oracle_chat, question).strip()

        history.append(("player", question))
        history.append(("oracle", answer))

        print(f"Q {question_number}: {question}")
        print(f"A {question_number}: {answer}\n")

        question = send_message(player_chat, f"Answer: {answer}")

    final_guess = send_message(player_chat, "Based on all the questions and answers, make your final guess. Output only the name of the entity.").strip()

    print(f"Final Guess: {final_guess}")
    history.append(("player", final_guess))
    
    if final_guess.lower() == name.lower():
        print("Result: Correct!\n")
        return 1, history
    else:
        print(f"Result: Incorrect! The correct answer was: {name}\n")
        return 0, history