# game.py

class SmallBoard:
    def __init__(self):
        self.reset()
    
    def reset(self):
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.winner = None
        self.game_over = False

    def is_valid_move(self, row, col):
        return 0 <= row < 3 and 0 <= col < 3 and self.board[row][col] == ' ' and not self.game_over

    def make_move(self, row, col, player):
        if self.is_valid_move(row, col):
            self.board[row][col] = player
            self.check_game_state(player)
            return True
        return False

    def check_game_state(self, player):
        # Check rows and columns.
        for i in range(3):
            if all(self.board[i][j] == player for j in range(3)):
                self.winner = player
                self.game_over = True
                return
            if all(self.board[j][i] == player for j in range(3)):
                self.winner = player
                self.game_over = True
                return
        # Check diagonals.
        if (self.board[0][0] == self.board[1][1] == self.board[2][2] == player) or \
           (self.board[0][2] == self.board[1][1] == self.board[2][0] == player):
            self.winner = player
            self.game_over = True
            return
        # Check for draw.
        if self.is_draw():
            # Mark draw explicitly instead of setting winner to None.
            self.winner = "DRAW"
            self.game_over = True

    def is_draw(self):
        return all(self.board[i][j] != ' ' for i in range(3) for j in range(3))

    def get_winner(self):
        return self.winner

    def clone(self):
        new_board = SmallBoard()
        new_board.board = [row[:] for row in self.board]
        new_board.winner = self.winner
        new_board.game_over = self.game_over
        return new_board

    def __str__(self):
        rows = []
        for row in self.board:
            rows.append(" ".join(row))
        return "\n".join(rows)


class UltimateTicTacToe:
    def __init__(self):
        self.reset()

    def reset(self):
        # Create a 3x3 grid of small boards.
        self.boards = [[SmallBoard() for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.active_board = None  # When None, any board (that is not finished) is allowed.
        self.game_over = False
        self.winner = None

    def is_valid_move(self, sub_r, sub_c, cell_r, cell_c):
        # Check sub-board indices.
        if not (0 <= sub_r < 3 and 0 <= sub_c < 3):
            return False
        board = self.boards[sub_r][sub_c]
        if board.game_over:
            return False
        # If an active board is set, the move must be in that board.
        if self.active_board is not None and (sub_r, sub_c) != self.active_board:
            return False
        return board.is_valid_move(cell_r, cell_c)

    def make_move(self, sub_r, sub_c, cell_r, cell_c):
        if not self.is_valid_move(sub_r, sub_c, cell_r, cell_c) or self.game_over:
            return False
        
        board = self.boards[sub_r][sub_c]
        move_made = board.make_move(cell_r, cell_c, self.current_player)
        if not move_made:
            return False

        # Update global state based on the status of small boards.
        self.update_global_state()
        
        # Determine the next active board from the cell chosen.
        next_active = (cell_r, cell_c)
        # If that board is already finished, then next move is free (any valid board).
        if self.boards[next_active[0]][next_active[1]].game_over:
            self.active_board = None
        else:
            self.active_board = next_active

        # Toggle current player if game is not over.
        if not self.game_over:
            self.current_player = 'O' if self.current_player == 'X' else 'X'
        return True

    def update_global_state(self):
        # Build a virtual 3x3 global board.
        # IMPORTANT: Drawn sub-boards are now explicitly marked as "DRAW".
        global_board = [[' ' for _ in range(3)] for _ in range(3)]
        for i in range(3):
            for j in range(3):
                winner = self.boards[i][j].get_winner()
                # If a board ended in a draw, keep it as "DRAW" rather than blank.
                global_board[i][j] = winner if winner is not None else ' '
        
        # Normal win checks on the virtual global board.
        for i in range(3):
            if global_board[i][0] != ' ' and global_board[i][0] != "DRAW" and all(global_board[i][j] == global_board[i][0] for j in range(3)):
                self.winner = global_board[i][0]
                self.game_over = True
                return
            if global_board[0][i] != ' ' and global_board[0][i] != "DRAW" and all(global_board[j][i] == global_board[0][i] for j in range(3)):
                self.winner = global_board[0][i]
                self.game_over = True
                return
        if global_board[0][0] != ' ' and global_board[0][0] != "DRAW" and global_board[0][0] == global_board[1][1] == global_board[2][2]:
            self.winner = global_board[0][0]
            self.game_over = True
            return
        if global_board[0][2] != ' ' and global_board[0][2] != "DRAW" and global_board[0][2] == global_board[1][1] == global_board[2][0]:
            self.winner = global_board[0][2]
            self.game_over = True
            return

        # If all sub-boards are finished, declare the game a draw.
        all_finished = all(self.boards[i][j].game_over for i in range(3) for j in range(3))
        if all_finished:
            self.game_over = True
            self.winner = None
            return

        # --- New Check: Determine if a win is still possible ---
        # Define global winning combinations.
        winning_combos = [
            [(0,0), (0,1), (0,2)],
            [(1,0), (1,1), (1,2)],
            [(2,0), (2,1), (2,2)],
            [(0,0), (1,0), (2,0)],
            [(0,1), (1,1), (2,1)],
            [(0,2), (1,2), (2,2)],
            [(0,0), (1,1), (2,2)],
            [(0,2), (1,1), (2,0)]
        ]

        def can_win(player):
            for combo in winning_combos:
                # A winning line is possible for player if every cell in the combo is either
                # won by 'player' or still unfinished (represented by ' ').
                # Note: A cell marked as "DRAW" blocks any winning possibility.
                if all(global_board[r][c] in [player, ' '] for (r, c) in combo):
                    return True
            return False

        # If neither player can form a winning line, end the game as a draw.
        if not can_win('X') and not can_win('O'):
            self.game_over = True
            self.winner = None
            return

    def get_valid_moves(self):
        moves = []
        if self.active_board is not None:
            sub_r, sub_c = self.active_board
            board = self.boards[sub_r][sub_c]
            for i in range(3):
                for j in range(3):
                    if board.is_valid_move(i, j):
                        moves.append((sub_r, sub_c, i, j))
        else:
            # Any board that is not finished.
            for sub_r in range(3):
                for sub_c in range(3):
                    board = self.boards[sub_r][sub_c]
                    if not board.game_over:
                        for i in range(3):
                            for j in range(3):
                                if board.is_valid_move(i, j):
                                    moves.append((sub_r, sub_c, i, j))
        return moves

    def get_winner(self):
        return self.winner

    def clone(self):
        new_game = UltimateTicTacToe()
        new_game.boards = [[self.boards[i][j].clone() for j in range(3)] for i in range(3)]
        new_game.current_player = self.current_player
        new_game.active_board = self.active_board
        new_game.game_over = self.game_over
        new_game.winner = self.winner
        return new_game

    def print_board(self):
        # Build a combined string to display the 9 small boards with better formatting
        lines = []
        for big_row in range(3):
            # Print each row of cells within the small boards
            for small_row in range(3):
                line = ""
                for big_col in range(3):
                    board = self.boards[big_row][big_col]
                    row_cells = board.board[small_row]
                    # Format each cell in the small board
                    line += " " + " | ".join(row_cells) + " "
                    if big_col < 2:
                        line += " ║ "  # Thick separator between big boards
                lines.append(line)
                
                # Add horizontal separator within small boards (but not after last row)
                if small_row < 2:
                    separator = ""
                    for big_col in range(3):
                        separator += "───┼───┼───"
                        if big_col < 2:
                            separator += " ║ "
                    lines.append(separator)
            
            # Add thick horizontal separator between big board rows
            if big_row < 2:
                thick_sep = ""
                for big_col in range(3):
                    thick_sep += "═══════════"
                    if big_col < 2:
                        thick_sep += "═╬═"
                lines.append(thick_sep)
        
        print("\n".join(lines))
        print()  # Empty line for spacing
        if self.active_board is None:
            print("Next move: Any available board")
        else:
            print(f"Next move must be in board ({self.active_board[0]}, {self.active_board[1]})")
        print(f"Current player: {self.current_player}")


def human_vs_human():
    game = UltimateTicTacToe()
    while not game.game_over:
        game.print_board()
        print(f"Player {game.current_player}'s turn")
        try:
            print("Enter move as: sub-board row, sub-board col, cell row, cell col (each 0-2)")
            move_input = input("Your move: ")
            parts = move_input.split()
            if len(parts) != 4:
                print("Please enter 4 numbers separated by spaces.")
                continue
            sub_r, sub_c, cell_r, cell_c = map(int, parts)
            if not game.make_move(sub_r, sub_c, cell_r, cell_c):
                print("Invalid move! Try again.")
        except ValueError:
            print("Please enter valid numbers.")
    game.print_board()
    winner = game.get_winner()
    if winner:
        print(f"Player {winner} wins!")
    else:
        print("It's a draw!")


def human_vs_ai(ai):
    game = UltimateTicTacToe()
    human_player = 'X'  # Human plays X
    ai_player = 'O'
    print(f"You are playing as {human_player} against {ai.name}")
    while not game.game_over:
        game.print_board()
        if game.current_player == human_player:
            try:
                print("Your turn")
                print("Enter move as: sub-board row, sub-board col, cell row, cell col (each 0-2)")
                move_input = input("Your move: ")
                parts = move_input.split()
                if len(parts) != 4:
                    print("Please enter 4 numbers separated by spaces.")
                    continue
                sub_r, sub_c, cell_r, cell_c = map(int, parts)
                if not game.make_move(sub_r, sub_c, cell_r, cell_c):
                    print("Invalid move! Try again.")
            except ValueError:
                print("Please enter valid numbers.")
        else:
            print(f"{ai.name} is thinking...")
            move = ai.get_move(game)
            if move is None:
                print("No valid moves for AI!")
                break
            game.make_move(*move)
            print(f"{ai.name} played in board ({move[0]}, {move[1]}) at cell ({move[2]}, {move[3]})")
    game.print_board()
    winner = game.get_winner()
    if winner == human_player:
        print("You win!")
    elif winner == ai_player:
        print(f"{ai.name} wins!")
    else:
        print("It's a draw!")