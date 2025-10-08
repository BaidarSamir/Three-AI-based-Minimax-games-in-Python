# Three Classic Board Games with Minimax AI

A Python implementation of Othello, Pentago, and Ultimate Tic-Tac-Toe featuring AI opponents powered by the Minimax algorithm with alpha-beta pruning.

## Overview

This project implements three strategic board games with varying levels of AI opponents. Each game uses custom heuristic evaluation functions and the Minimax algorithm to create challenging computer opponents.

## Games Included

- **Othello (Reversi)**: Classic 8x8 board game of capturing and flipping pieces
- **Pentago**: Strategic 6x6 board game with rotating quadrants
- **Ultimate Tic-Tac-Toe**: Advanced 9x9 version of Tic-Tac-Toe with nested boards

## Features

- Three difficulty levels for AI opponents:
  - Easy (shallow search depth)
  - Medium (moderate search with time limits)
  - Hard (deep search with advanced heuristics)
- Tournament mode for AI performance testing
- Graphical user interface for all games
- Performance statistics tracking
- Move validation and legal move highlighting

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/Three-AI-based-Minimax-games-in-Python.git
cd Three-AI-based-Minimax-games-in-Python
```

2. Install required dependencies:
```bash
pip install tkinter
```

## Usage

Run the game launcher:
```bash
python game_launcher.py
```

Select a game and mode:
- Human vs Human
- Human vs AI (Easy/Medium/Hard)
- AI Tournament

## Project Structure

```
Three-AI-based-Minimax-games-in-Python/
├── Ai-othello/          # Othello implementation
├── AI-Pentago/          # Pentago implementation
├── Ai-tictactoe/        # Ultimate Tic-Tac-Toe implementation
└── game_launcher.py     # Main GUI launcher
```

## Technical Details

- Language: Python 3.x
- GUI Framework: Tkinter
- AI Algorithm: Minimax with α-β pruning
- Platform: Windows/Linux/MacOS

## Development

To add features or fix bugs:

1. Fork the repository
2. Create a feature branch
3. Submit a pull request

## Testing

Run the built-in tournament mode to test AI performance:
```bash
python -m unittest discover tests
```

## License

MIT License - Feel free to use and modify the code

## Contributors

- Main Developer: [Your Name]
- Project Supervisor: [Supervisor Name]

## Acknowledgments

- Based on classic board game implementations
- Inspired by academic research on game theory
- Built for educational purposes