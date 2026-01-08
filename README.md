# AI Game Referee – Rock Paper Scissors Plus

## Overview
This project implements a minimal conversational AI referee for a game of Rock–Paper–Scissors–Plus.
The solution is built in Python using **Google Agent Development Kit (ADK)** and demonstrates clean
agent orchestration, tool-based logic separation, and deterministic state management.

The referee runs a best-of-three game, validates user input, enforces rules, tracks state across turns,
and terminates automatically after three rounds.

## Game Rules
- Best of 3 rounds
- Valid moves: rock, paper, scissors, bomb
- Bomb can be used only once per player
- Bomb beats all other moves
- Bomb vs bomb results in a draw
- Invalid input wastes the round
- Game ends automatically after 3 rounds

## State Model
The game state is represented as a dictionary containing:

- `round`: current round number
- `max_rounds`: fixed at 3
- `user_score`: number of rounds won by the user
- `bot_score`: number of rounds won by the bot
- `user_bomb_used`: tracks bomb usage by the user
- `bot_bomb_used`: tracks bomb usage by the bot
- `history`: list of per-round results

All state mutations are performed **only via ADK tools**, never inside the agent logic.

## Tool Design (Google ADK)
The following functions are implemented as **ADK tools**:

### `validate_move`
- Validates user input
- Enforces bomb usage constraints
- Prevents invalid actions from entering game logic

### `resolve_round`
- Determines round outcome using:
  1. Draw checks
  2. Bomb dominance rules
  3. Standard Rock–Paper–Scissors logic

### `update_game_state`
- Updates scores
- Tracks bomb usage
- Records round history
- Advances the round counter

This tool-based design cleanly separates intent validation, logic resolution, and state mutation.

## Agent Design
A single ADK agent (`RPSReferee`) is used as the orchestrator.
The agent is responsible for:
- Driving the conversational flow
- Invoking tools for validation, resolution, and state updates
- Ensuring the game terminates after the maximum number of rounds

The agent itself does not store game state, ensuring deterministic behavior and easier reasoning.

## Tradeoffs
- The bot uses random move selection instead of a strategic policy
- The interface is CLI-based for simplicity

These choices prioritize clarity, correctness, and alignment with the assignment constraints.

## Future Improvements
Given more time, the system could be extended with:
- Smarter bot strategies
- Structured JSON outputs
- Replay summaries using game history
- Multiple difficulty levels

## How to Run
```bash
python game.py
