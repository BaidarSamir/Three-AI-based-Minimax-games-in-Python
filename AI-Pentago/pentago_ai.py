# ai.py  — full, self-contained module for Pentago AIs
import math
import time
from pentago_game import PentagoGame


# ───────────────────────────────────────────────────────────────
#  Base class
# ───────────────────────────────────────────────────────────────
class AI:
    def __init__(self, player: str):
        self.player = player
        self.opponent = 'W' if player == 'B' else 'B'
        self.name = "Base AI"
        self.moves_evaluated = 0
        self.thinking_time = 0.0

    def get_valid_moves(self, game):
        return game.get_valid_moves()

    def get_move(self, game):
        raise NotImplementedError("Must implement get_move()")

# ───────────────────────────────────────────────────────────────
#  Shared evaluation helpers
# ───────────────────────────────────────────────────────────────
def evaluate_simple(game: PentagoGame, player: str) -> float:
    """Count-based heuristic (rows/cols/diags of length 5) + centre bonus."""
    opponent = 'W' if player == 'B' else 'B'
    board = game.get_combined_board()
    score = 0.0

    def line_value(line):
        if player in line and opponent in line:
            return 0.0           # blocked
        p = line.count(player)
        o = line.count(opponent)
        if p and not o: return 10 ** p
        if o and not p: return -(10 ** o)
        return 0.0

    # horizontal / vertical
    for r in range(6):
        for c in range(2):
            score += line_value(board[r][c:c+5])
    for c in range(6):
        for r in range(2):
            score += line_value([board[r+i][c] for i in range(5)])

    # diagonals
    for r in range(2):
        for c in range(2):
            score += line_value([board[r+i][c+i] for i in range(5)])
    for r in range(2):
        for c in range(4, 6):
            score += line_value([board[r+i][c-i] for i in range(5)])

    # centre (4 inner cells)
    for r in range(2, 4):
        for c in range(2, 4):
            if board[r][c] == player:   score += 5
            elif board[r][c] == opponent: score -= 5
    return score

def evaluate_advanced(game: PentagoGame, player: str) -> float:
    """
    Enhanced evaluation with:
      • pattern recognition (4-in-row & 3-in-row)
      • quadrant control & corner bonus
      • strategic central positions
      • targeted next-turn win/block lookahead (only on open-4 windows)
    """
    opponent = 'W' if player == 'B' else 'B'
    board = game.get_combined_board()
    score = evaluate_simple(game, player)

    # 1) Pattern recognition (4-in-row & 3-in-row)
    def check_patterns(line):
        s = ''.join(line)
        p4, p4o = f"{player*4} ", f" {player*4}"
        o4, o4o = f"{opponent*4} ", f" {opponent*4}"
        p3 = [f"{player*3}  ", f" {player*3} ", f"  {player*3}"]
        o3 = [f"{opponent*3}  ", f" {opponent*3} ", f"  {opponent*3}"]
        b = 0
        if p4 in s or p4o in s: b += 1000
        if o4 in s or o4o in s: b -= 1000
        if any(p in s for p in p3): b += 200
        if any(o in s for o in o3): b -= 200
        return b

    for r in range(6):
        score += check_patterns(board[r])
    for c in range(6):
        score += check_patterns([board[r][c] for r in range(6)])
    score += check_patterns([board[i][i] for i in range(6)])
    score += check_patterns([board[i][5-i] for i in range(6)])

    # 2) Quadrant control + corner bonus
    for qr in range(2):
        for qc in range(2):
            quad = [board[qr*3+r][qc*3+c] for r in range(3) for c in range(3)]
            p, o = quad.count(player), quad.count(opponent)
            score += 30 * (p - o)
            for dr, dc in [(0,0),(0,2),(2,0),(2,2)]:
                cell = board[qr*3+dr][qc*3+dc]
                if   cell == player:    score += 15
                elif cell == opponent:  score -= 15

    # 3) Strategic center positions
    for (r, c) in [(1,1),(1,4),(4,1),(4,4),(2,2),(2,3),(3,2),(3,3)]:
        cell = board[r][c]
        if cell == player:     score += 25
        elif cell == opponent: score -= 25

    # 4) Build a tiny set of “critical” cells that lie in an open-4 window
    critical = set()
    def collect_open4(window, coords):
        # window: list of 5 cells, coords: parallel list of (r,c)
        if window.count(player)==4 and window.count(' ')==1:
            critical.add(coords[window.index(' ')])
        if window.count(opponent)==4 and window.count(' ')==1:
            critical.add(coords[window.index(' ')])

    # horizontal
    for r in range(6):
        for c in range(2):
            w = board[r][c:c+5]
            coords = [(r, c+i) for i in range(5)]
            collect_open4(w, coords)
    # vertical
    for c in range(6):
        for r in range(2):
            w = [board[r+i][c] for i in range(5)]
            coords = [(r+i, c) for i in range(5)]
            collect_open4(w, coords)
    # diag TL–BR
    for r in range(2):
        for c in range(2):
            w = [board[r+i][c+i] for i in range(5)]
            coords = [(r+i, c+i) for i in range(5)]
            collect_open4(w, coords)
    # diag TR–BL
    for r in range(2):
        for c in range(4,6):
            w = [board[r+i][c-i] for i in range(5)]
            coords = [(r+i, c-i) for i in range(5)]
            collect_open4(w, coords)

    # 5) Next-turn win / block only on those critical cells
    for (r,c) in critical:
        qr, qc = r//3, c//3
        # try both rotations in that quadrant
        for d in ('R','L'):
            t = game.clone()
            t.current_player = player
            if not t.place_marble(r,c): 
                continue
            t.rotate_quadrant(qr, qc, d)
            if t.game_over and t.winner == player:
                score += 4000
                break
        else:
            continue
        break

    for (r,c) in critical:
        qr, qc = r//3, c//3
        for d in ('R','L'):
            t = game.clone()
            t.current_player = opponent
            if not t.place_marble(r,c):
                continue
            t.rotate_quadrant(qr, qc, d)
            if t.game_over and t.winner == opponent:
                score -= 4000
                break
        else:
            continue
        break

    return score
# ───────────────────────────────────────────────────────────────
#  Easy AI  (depth-1, simple heuristic + immediate win/block)
# ───────────────────────────────────────────────────────────────
class EasyAI(AI):
    def __init__(self, player):
        super().__init__(player)
        self.name = "Easy AI"
        self.max_depth = 1

    def minimax(self, game, depth, α, β, maxi):
        self.moves_evaluated += 1
        if game.game_over or depth == self.max_depth:
            return evaluate_simple(game, self.player)
        if maxi:
            v = -math.inf
            for mv in game.get_valid_moves():
                g2 = game.clone(); g2.make_move(*mv)
                v = max(v, self.minimax(g2, depth+1, α, β, False))
                α = max(α, v)
                if α >= β: break
            return v
        else:
            v = math.inf
            for mv in game.get_valid_moves():
                g2 = game.clone(); g2.make_move(*mv)
                v = min(v, self.minimax(g2, depth+1, α, β, True))
                β = min(β, v)
                if α >= β: break
            return v

    def get_move(self, game):
        self.moves_evaluated = 0
        t0 = time.time()
        # immediate win
        for mv in game.get_valid_moves():
            t = game.clone(); t.make_move(*mv)
            if t.game_over and t.winner == self.player:
                self.thinking_time = time.time()-t0
                return mv
        # immediate block
        for mv in game.get_valid_moves():
            t = game.clone(); t.make_move(*mv)
            if t.game_over and t.winner == self.opponent:
                self.thinking_time = time.time()-t0
                return mv
        # minimax
        best, best_score = None, -math.inf
        α, β = -math.inf, math.inf
        for mv in game.get_valid_moves():
            g2 = game.clone(); g2.make_move(*mv)
            sc = self.minimax(g2, 1, α, β, False)
            if sc > best_score:
                best_score, best = sc, mv
            α = max(α, best_score)
        self.thinking_time = time.time() - t0
        return best

# ───────────────────────────────────────────────────────────────
#  Medium AI (depth-2, simple heuristic + immediate win/block + forced-block)
# ───────────────────────────────────────────────────────────────
class MediumAI(AI):
    def __init__(self, player):
        super().__init__(player)
        self.name = "Medium AI"
        self.max_depth = 2

    def minimax(self, game, depth, α, β, maxi):
        self.moves_evaluated += 1
        if game.game_over or depth == self.max_depth:
            return evaluate_simple(game, self.player)
        if maxi:
            v = -math.inf
            for mv in game.get_valid_moves():
                g2 = game.clone(); g2.make_move(*mv)
                v = max(v, self.minimax(g2, depth+1, α, β, False))
                α = max(α, v)
                if α >= β: break
            return v
        else:
            v = math.inf
            for mv in game.get_valid_moves():
                g2 = game.clone(); g2.make_move(*mv)
                v = min(v, self.minimax(g2, depth+1, α, β, True))
                β = min(β, v)
                if α >= β: break
            return v

    def get_move(self, game):
        self.moves_evaluated = 0
        t0 = time.time()
        # immediate win
        for mv in game.get_valid_moves():
            t = game.clone(); t.make_move(*mv)
            if t.game_over and t.winner == self.player:
                self.thinking_time = time.time()-t0
                return mv
        # immediate block
        for mv in game.get_valid_moves():
            t = game.clone(); t.make_move(*mv)
            if t.game_over and t.winner == self.opponent:
                self.thinking_time = time.time()-t0
                return mv
        # minimax
        best, best_score = None, -math.inf
        α, β = -math.inf, math.inf
        for mv in game.get_valid_moves():
            g2 = game.clone(); g2.make_move(*mv)
            sc = self.minimax(g2, 1, α, β, False)
            if sc > best_score:
                best_score, best = sc, mv
            α = max(α, best_score)
        self.thinking_time = time.time() - t0
        return best

# ───────────────────────────────────────────────────────────────
#  Hard AI (depth-2, all heuristics + double-threat + symmetry + over-stack)
# ───────────────────────────────────────────────────────────────
class HardAI(AI):
    def __init__(self, player):
        super().__init__(player)
        self.name = "Hard AI"
        self.max_depth = 2

    def _count_open_windows(self, board, player):
        """Count how many 5-cell windows contain exactly 4 of `player` and 1 blank."""
        cnt = 0
        opp = 'W' if player=='B' else 'B'
        # horizontal
        for r in range(6):
            for c in range(2):
                w = board[r][c:c+5]
                if w.count(player)==4 and w.count(' ')==1 and opp not in w:
                    cnt += 1
        # vertical
        for c in range(6):
            for r in range(2):
                w = [board[r+i][c] for i in range(5)]
                if w.count(player)==4 and w.count(' ')==1 and opp not in w:
                    cnt += 1
        # diag TL–BR
        for r in range(2):
            for c in range(2):
                w = [board[r+i][c+i] for i in range(5)]
                if w.count(player)==4 and w.count(' ')==1 and opp not in w:
                    cnt += 1
        # diag TR–BL
        for r in range(2):
            for c in range(4,6):
                w = [board[r+i][c-i] for i in range(5)]
                if w.count(player)==4 and w.count(' ')==1 and opp not in w:
                    cnt += 1
        return cnt

    def minimax(self, game, depth, α, β, maxi):
        self.moves_evaluated += 1
        if game.game_over or depth == self.max_depth:
            # leaf uses advanced evaluator
            return evaluate_advanced(game, self.player)
        if maxi:
            v = -math.inf
            for mv in game.get_valid_moves():
                g2 = game.clone(); g2.make_move(*mv)
                v = max(v, self.minimax(g2, depth+1, α, β, False))
                α = max(α, v)
                if α >= β: break
            return v
        else:
            v = math.inf
            for mv in game.get_valid_moves():
                g2 = game.clone(); g2.make_move(*mv)
                v = min(v, self.minimax(g2, depth+1, α, β, True))
                β = min(β, v)
                if α >= β: break
            return v

    def get_move(self, game):
        self.moves_evaluated = 0
        t0 = time.time()
        last = game.last_move

        # 1) immediate win
        for mv in game.get_valid_moves():
            t = game.clone(); t.make_move(*mv)
            if t.game_over and t.winner == self.player:
                self.thinking_time = time.time()-t0
                return mv
        # 2) immediate block
        for mv in game.get_valid_moves():
            t = game.clone(); t.make_move(*mv)
            if t.game_over and t.winner == self.opponent:
                self.thinking_time = time.time()-t0
                return mv
        # 3) double-threat: two separate open-4 windows
        for mv in game.get_valid_moves():
            t = game.clone(); t.make_move(*mv)
            if self._count_open_windows(t.get_combined_board(), self.player) >= 2:
                self.thinking_time = time.time()-t0
                return mv

        # 4) prioritize & order moves by a light static score
        scored = []
        for mv in game.get_valid_moves():
            t = game.clone(); t.make_move(*mv)
            sc = evaluate_simple(t, self.player)
            # center-symmetry bonus
            if last and (mv[0],mv[1]) == (5-last[0], 5-last[1]):
                sc += 300
            # over-stack penalty per quadrant
            for qr in range(2):
                for qc in range(2):
                    cells = t.quadrants[qr][qc].cells
                    p = sum(row.count(self.player) for row in cells)
                    if p >= 4:
                        sc -= 300
            scored.append((sc,mv))

        # sort descending
        scored.sort(reverse=True, key=lambda x: x[0])
        ordered = [mv for _,mv in scored]

        # 5) alpha-beta on that ordering
        best, best_score = None, -math.inf
        α, β = -math.inf, math.inf
        for mv in ordered:
            g2 = game.clone(); g2.make_move(*mv)
            sc = self.minimax(g2, 1, α, β, False)
            if sc > best_score:
                best_score, best = sc, mv
            α = max(α, best_score)

        self.thinking_time = time.time() - t0
        return best
