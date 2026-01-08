try:
    from google.adk import tool
except ImportError:
    # Fallback decorator if ADK is not installed locally
    def tool(func):
        return func


VALID_MOVES = ["rock", "paper", "scissors", "bomb"]


@tool
def validate_move(move: str, bomb_used: bool):
    move = move.lower().strip()

    if move not in VALID_MOVES:
        return {
            "valid": False,
            "reason": "Invalid move"
        }

    if move == "bomb" and bomb_used:
        return {
            "valid": False,
            "reason": "Bomb already used"
        }

    return {
        "valid": True,
        "move": move
    }


@tool
def resolve_round(user_move: str, bot_move: str):
    # Draw case
    if user_move == bot_move:
        return "draw"

    # Bomb logic
    if user_move == "bomb" and bot_move != "bomb":
        return "user"
    if bot_move == "bomb" and user_move != "bomb":
        return "bot"

    # Rock-Paper-Scissors logic
    winning_pairs = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    if winning_pairs.get(user_move) == bot_move:
        return "user"
    else:
        return "bot"


@tool
def update_game_state(game_state: dict, round_winner: str, user_move: str, bot_move: str):
    # Update scores
    if round_winner == "user":
        game_state["user_score"] += 1
    elif round_winner == "bot":
        game_state["bot_score"] += 1

    # Track bomb usage
    if user_move == "bomb":
        game_state["user_bomb_used"] = True
    if bot_move == "bomb":
        game_state["bot_bomb_used"] = True

    # Save round history
    game_state["history"].append({
        "round": game_state["round"],
        "user_move": user_move,
        "bot_move": bot_move,
        "winner": round_winner
    })

    # Increment round
    game_state["round"] += 1

    return game_state
