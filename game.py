try:
    from google.adk import Agent
except ImportError:
    Agent = None  # Allows local execution without ADK


from tools import validate_move, resolve_round, update_game_state
import random

agent = Agent(
    name="RPSReferee",
    description="Referee agent for Rock Paper Scissors Plus"
)if Agent else None

def init_game_state():
    return {
        "round": 1,
        "max_rounds": 3,
        "user_score": 0,
        "bot_score": 0,
        "user_bomb_used": False,
        "bot_bomb_used": False,
        "history": []
    }


def get_bot_move(bot_bomb_used: bool):
    moves = ["rock", "paper", "scissors"]

    # Bot can use bomb only once
    if not bot_bomb_used:
        moves.append("bomb")

    return random.choice(moves)


def explain_rules():
    print("Welcome to Rock-Paper-Scissors-Plus!")
    print("Valid moves: rock, paper, scissors, bomb")
    print("Bomb can be used only once and beats all moves.")
    print("Game is best of 3 rounds.")
    print("Invalid input wastes the round.\n")


def play_game():
    game_state = init_game_state()
    explain_rules()

    while game_state["round"] <= game_state["max_rounds"]:
        print(f"--- Round {game_state['round']} ---")

        user_input = input("Enter your move: ")

        # Validate user move
        validation = validate_move(user_input, game_state["user_bomb_used"])

        if not validation["valid"]:
            print(f"Invalid move: {validation['reason']}")
            print("Round wasted.\n")

            user_move = "invalid"
            bot_move = "none"
            round_winner = "draw"

        else:
            user_move = validation["move"]
            bot_move = get_bot_move(game_state["bot_bomb_used"])
            round_winner = resolve_round(user_move, bot_move)

            print(f"You played: {user_move}")
            print(f"Bot played: {bot_move}")

            if round_winner == "draw":
                print("Round result: Draw\n")
            else:
                print(f"Round winner: {round_winner}\n")

        # Update game state via tool
        game_state = update_game_state(
            game_state,
            round_winner,
            user_move,
            bot_move
        )

    # Final Result
    print("=== Game Over ===")
    print(f"Your score: {game_state['user_score']}")
    print(f"Bot score: {game_state['bot_score']}")

    if game_state["user_score"] > game_state["bot_score"]:
        print("Final Result: You win!")
    elif game_state["user_score"] < game_state["bot_score"]:
        print("Final Result: Bot wins!")
    else:
        print("Final Result: Draw!")


if __name__ == "__main__":
    play_game()
