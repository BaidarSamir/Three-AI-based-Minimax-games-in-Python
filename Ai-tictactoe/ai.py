# ai.py
import random
import math  # for cloning purposes in MediumAI random branch
# (if UltimateTicTacToe.clone isn't available here, you can import the base Game class)

class AI:
    def __init__(self, player):
        self.player = player
        self.opponent = 'O' if player == 'X' else 'X'
        self.name = "Base AI"
        self.moves_evaluated = 0
        self.last_score = None

    def get_valid_moves(self, game):
        return game.get_valid_moves()

# --- Heuristic Functions for Easy & Medium ---

def evaluate_line_for_board(line, player):
    opponent = 'O' if player == 'X' else 'X'
    if player in line and opponent in line:
        return 0
    if player in line:
        return 10 ** line.count(player)
    if opponent in line:
        return -(10 ** line.count(opponent))
    return 0

def evaluate_subboard(board, player):
    score = 0
    center = board.board[1][1]
    if center == player:
        score += 20
    elif center == ('O' if player == 'X' else 'X'):
        score -= 20
    # rows, cols, diags
    for r in range(3):
        score += evaluate_line_for_board(board.board[r], player)
    for c in range(3):
        col = [board.board[r][c] for r in range(3)]
        score += evaluate_line_for_board(col, player)
    diag1 = [board.board[i][i] for i in range(3)]
    diag2 = [board.board[i][2-i] for i in range(3)]
    score += evaluate_line_for_board(diag1, player)
    score += evaluate_line_for_board(diag2, player)
    return score

def evaluate_ultimate(game, player):
    opponent = 'O' if player == 'X' else 'X'
    score = 0
    # local
    for i in range(3):
        for j in range(3):
            sb = game.boards[i][j]
            if sb.winner == player:
                score += 10000
            elif sb.winner == opponent:
                score -= 10000
            else:
                score += evaluate_subboard(sb, player)
    # global
    global_board = [[' ']*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            w = game.boards[i][j].winner
            global_board[i][j] = w if w and w!='DRAW' else ' '
    for r in range(3):
        score += evaluate_line_for_board(global_board[r], player)*10
    for c in range(3):
        col = [global_board[r][c] for r in range(3)]
        score += evaluate_line_for_board(col, player)*10
    diag1 = [global_board[i][i] for i in range(3)]
    diag2 = [global_board[i][2-i] for i in range(3)]
    score += evaluate_line_for_board(diag1, player)*10
    score += evaluate_line_for_board(diag2, player)*10
    return score

# --- Hard heuristic ---

def evaluate_hard(game, player):
    opponent = 'O' if player == 'X' else 'X'
    score = evaluate_ultimate(game, player)
    score += len(game.get_valid_moves())
    for i in range(3):
        for j in range(3):
            sb = game.boards[i][j]
            if sb.game_over:
                continue
            player_threats = opp_threats = 0
            lines = []
            lines.extend(sb.board)
            lines.extend([[sb.board[r][c] for r in range(3)] for c in range(3)])
            lines.append([sb.board[k][k] for k in range(3)])
            lines.append([sb.board[k][2-k] for k in range(3)])
            for line in lines:
                if line.count(player)==2 and line.count(' ')==1:
                    player_threats += 1
                if line.count(opponent)==2 and line.count(' ')==1:
                    opp_threats += 1
            if player_threats>=2:
                score += 300
            if opp_threats>=2:
                score -= 300
    return score

# --- AI classes ---

class EasyAI(AI):
    def __init__(self, player):
        super().__init__(player)
        self.name = "Easy AI"
    def get_move(self, game):
        self.moves_evaluated = 0
        best_score = -math.inf
        best_move = None
        for mv in self.get_valid_moves(game):
            g2 = game.clone()
            g2.make_move(*mv)
            self.moves_evaluated += 1
            sc = evaluate_ultimate(g2, self.player)
            if sc > best_score:
                best_score, best_move = sc, mv
        self.last_score = best_score
        return best_move

class MediumAI(AI):
    def __init__(self, player):
        super().__init__(player)
        self.name = "Medium AI"
        self.max_depth = 3
        self.strategic_error_rate = 0.3
    def minimax(self, game, depth, is_maximizing):
        self.moves_evaluated += 1
        if game.game_over or depth==self.max_depth:
            return evaluate_ultimate(game, self.player)
        if is_maximizing:
            best = -math.inf
            for mv in game.get_valid_moves():
                g2 = game.clone(); g2.make_move(*mv)
                best = max(best, self.minimax(g2, depth+1, False))
            return best
        else:
            worst = math.inf
            for mv in game.get_valid_moves():
                g2 = game.clone(); g2.make_move(*mv)
                worst = min(worst, self.minimax(g2, depth+1, True))
            return worst
    def get_move(self, game):
        self.moves_evaluated = 0
        # random error
        if random.random() < self.strategic_error_rate:
            mv = random.choice(self.get_valid_moves(game))
            g2 = game.clone(); g2.make_move(*mv)
            self.last_score = evaluate_ultimate(g2, self.player)
            return mv
        best_score = -math.inf
        best_moves = []
        for mv in self.get_valid_moves(game):
            g2 = game.clone(); g2.make_move(*mv)
            sc = self.minimax(g2, 1, False)
            if sc > best_score:
                best_score, best_moves = sc, [mv]
            elif sc == best_score:
                best_moves.append(mv)
        self.last_score = best_score
        return random.choice(best_moves)

class HardAI(AI):
    def __init__(self, player):
        super().__init__(player)
        self.name = "Hard AI"
        self.max_depth = 4
    def minimax(self, game, depth, alpha, beta, is_maximizing):
        self.moves_evaluated += 1
        if game.game_over or depth==self.max_depth:
            return evaluate_hard(game, self.player)
        if is_maximizing:
            value = -math.inf
            for mv in game.get_valid_moves():
                g2 = game.clone(); g2.make_move(*mv)
                value = max(value, self.minimax(g2, depth+1, alpha, beta, False))
                alpha = max(alpha, value)
                if alpha>=beta:
                    break
            return value
        else:
            value = math.inf
            for mv in game.get_valid_moves():
                g2 = game.clone(); g2.make_move(*mv)
                value = min(value, self.minimax(g2, depth+1, alpha, beta, True))
                beta = min(beta, value)
                if alpha>=beta:
                    break
            return value
    def get_move(self, game):
        self.moves_evaluated = 0
        best_score = -math.inf
        best_move = None
        alpha, beta = -math.inf, math.inf
        for mv in self.get_valid_moves(game):
            g2 = game.clone(); g2.make_move(*mv)
            sc = self.minimax(g2, 1, alpha, beta, False)
            if sc > best_score:
                best_score, best_move = sc, mv
            alpha = max(alpha, best_score)
        self.last_score = best_score
        return best_move
