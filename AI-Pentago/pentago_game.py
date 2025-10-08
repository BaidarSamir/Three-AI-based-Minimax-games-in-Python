# game.py

class Quadrant:
    def __init__(self):
        self.reset()
    
    def reset(self):
        self.cells = [[' ' for _ in range(3)] for _ in range(3)]
    
    def rotate_clockwise(self):
        new_cells = [[0]*3 for _ in range(3)]
        for r in range(3):
            for c in range(3):
                new_cells[c][2-r] = self.cells[r][c]
        self.cells = new_cells
    
    def rotate_counterclockwise(self):
        new_cells = [[0]*3 for _ in range(3)]
        for r in range(3):
            for c in range(3):
                new_cells[2-c][r] = self.cells[r][c]
        self.cells = new_cells
    
    def clone(self):
        q = Quadrant()
        q.cells = [row[:] for row in self.cells]
        return q

class PentagoGame:
    def __init__(self):
        self.reset()
    
    def reset(self):
        self.quadrants = [[Quadrant() for _ in range(2)] for _ in range(2)]
        self.current_player = 'B'  # B = Black, W = White
        self.game_over = False
        self.winner = None
        self.last_move = None
    
    def get_combined_board(self):
        board = [[' ']*6 for _ in range(6)]
        for qr in range(2):
            for qc in range(2):
                q = self.quadrants[qr][qc]
                for r in range(3):
                    for c in range(3):
                        board[qr*3 + r][qc*3 + c] = q.cells[r][c]
        return board
    
    def is_valid_move(self, row, col):
        if not (0 <= row < 6 and 0 <= col < 6):
            return False
        qr, qc = row//3, col//3
        r, c = row%3, col%3
        return self.quadrants[qr][qc].cells[r][c] == ' '
    
    def place_marble(self, row, col):
        if not self.is_valid_move(row, col) or self.game_over:
            return False
        qr, qc = row//3, col//3
        r, c = row%3, col%3
        self.quadrants[qr][qc].cells[r][c] = self.current_player
        self.last_move = (row, col)
        return True
    
    def rotate_quadrant(self, qr, qc, direction):
        if self.game_over or not (0 <= qr < 2 and 0 <= qc < 2):
            return False
        d = direction.upper()
        if d == 'R':
            self.quadrants[qr][qc].rotate_clockwise()
        elif d == 'L':
            self.quadrants[qr][qc].rotate_counterclockwise()
        else:
            return False
        self.check_game_state()
        if not self.game_over:
            self.current_player = 'W' if self.current_player=='B' else 'B'
        return True
    
    def make_move(self, row, col, qr, qc, direction):
        if not self.place_marble(row, col):
            return False
        return self.rotate_quadrant(qr, qc, direction)
    
    def check_game_state(self):
        b = self.get_combined_board()
        # horizontal
        for r in range(6):
            for c in range(2):
                if b[r][c] != ' ' and all(b[r][c+i]==b[r][c] for i in range(5)):
                    self.winner, self.game_over = b[r][c], True
                    return
        # vertical
        for c in range(6):
            for r in range(2):
                if b[r][c] != ' ' and all(b[r+i][c]==b[r][c] for i in range(5)):
                    self.winner, self.game_over = b[r][c], True
                    return
        # diag TL–BR
        for r in range(2):
            for c in range(2):
                if b[r][c] != ' ' and all(b[r+i][c+i]==b[r][c] for i in range(5)):
                    self.winner, self.game_over = b[r][c], True
                    return
        # diag TR–BL
        for r in range(2):
            for c in range(4,6):
                if b[r][c] != ' ' and all(b[r+i][c-i]==b[r][c] for i in range(5)):
                    self.winner, self.game_over = b[r][c], True
                    return
        # draw
        if all(b[r][c] != ' ' for r in range(6) for c in range(6)):
            self.winner, self.game_over = None, True
    
    def get_valid_moves(self):
        if self.game_over:
            return []
        moves = []
        for r in range(6):
            for c in range(6):
                if self.is_valid_move(r, c):
                    for qr in range(2):
                        for qc in range(2):
                            for d in ('R','L'):
                                moves.append((r, c, qr, qc, d))
        return moves
    
    def clone(self):
        ng = PentagoGame()
        ng.quadrants = [[q.clone() for q in row] for row in self.quadrants]
        ng.current_player = self.current_player
        ng.game_over = self.game_over
        ng.winner = self.winner
        ng.last_move = self.last_move
        return ng
    
    def print_board(self):
        b = self.get_combined_board()
        # column headers
        print("    " + "   ".join(str(c) for c in range(6)))
        # top border
        print("  ┌───┬───┬───╥───┬───┬───┐")
        for r in range(6):
            # row content
            print(f"{r} │ {b[r][0]} │ {b[r][1]} │ {b[r][2]} ║ {b[r][3]} │ {b[r][4]} │ {b[r][5]} │")
            # separators
            if r == 5:
                print("  └───┴───┴───╧───┴───┴───┘")
            elif r == 2:
                print("  ┠───┼───┼───╫───┼───┼───┨")
            else:
                print("  ├───┼───┼───╫───┼───┼───┤")
        print(f"\nNext to move: {'Black (B)' if self.current_player=='B' else 'White (W)'}")
        if self.last_move:
            print(f"Last move: row {self.last_move[0]}, col {self.last_move[1]}\n")

def human_vs_human():
    game = PentagoGame()
    while not game.game_over:
        game.print_board()
        print("🔷 HUMAN vs HUMAN 🔷")
        # placement
        while True:
            inp = input("→ Place marble [row col]: ")
            pts = inp.split()
            if len(pts)==2 and pts[0].isdigit() and pts[1].isdigit():
                r,c = map(int,pts)
                if game.place_marble(r,c):
                    break
            print("  ⚠ Invalid! Enter two digits 0–5, e.g. `2 4`.")
        game.print_board()
        # rotation
        while True:
            inp = input("→ Rotate quadrant [q_row q_col L/R]: ")
            pts = inp.split()
            if (len(pts)==3 and pts[0].isdigit() and pts[1].isdigit()
                    and pts[2].upper() in ('L','R')):
                qr,qc = map(int,pts[:2]); d=pts[2]
                if game.rotate_quadrant(qr,qc,d):
                    break
            print("  ⚠ Invalid! e.g. `0 1 L`.")
    # final result
    game.print_board()
    if game.winner:
        print(f"🏆 Player {'Black' if game.winner=='B' else 'White'} WINS! 🏆")
    else:
        print("🤝 It's a DRAW! 🤝")

def human_vs_ai(ai):
    game = PentagoGame()
    human, comp = 'B','W'
    print(f"🤖 {ai.name} Challenge! You play Black (B). 🤖\n")
    while not game.game_over:
        game.print_board()
        if game.current_player == human:
            # placement
            while True:
                inp = input("→ Your move: place [row col]: ")
                pts = inp.split()
                if len(pts)==2 and pts[0].isdigit() and pts[1].isdigit():
                    r,c = map(int,pts)
                    if game.place_marble(r,c):
                        break
                print("  ⚠ Invalid! Use two digits 0–5.")
            game.print_board()
            # rotation
            while True:
                inp = input("→ Then rotate [q_row q_col L/R]: ")
                pts = inp.split()
                if (len(pts)==3 and pts[0].isdigit() and pts[1].isdigit()
                        and pts[2].upper() in ('L','R')):
                    qr,qc = map(int,pts[:2]); d=pts[2]
                    if game.rotate_quadrant(qr,qc,d):
                        break
                print("  ⚠ Invalid! e.g. `1 0 R`.")
        else:
            # AI turn
            if hasattr(ai,'time_limit'):
                print(f"\n⏳ {ai.name} thinking (max {ai.time_limit:.0f}s)…")
            else:
                print(f"\n⏳ {ai.name} thinking…")
            move = ai.get_move(game)
            # report
            print(f"🕒 Thought {ai.thinking_time:.2f}s", end='')
            if hasattr(ai,'depth_reached'):
                print(f", depth {ai.depth_reached}")
            else:
                print()
            if not move:
                print("  ⚠ No move or timed out!")
                break
            r,c,qr,qc,d = move
            game.make_move(r,c,qr,qc,d)
            print(f"🤖 {ai.name} => placed ({r},{c}), rotated ({qr},{qc}) {d}\n")
    # final
    game.print_board()
    if game.winner == human:
        print("🎉 You WIN! 🎉")
    elif game.winner == comp:
        print(f"💥 {ai.name} WINS! 💥")
    else:
        print("🤝 DRAW! 🤝")
