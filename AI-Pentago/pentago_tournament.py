import random
from pentago_game import PentagoGame
from pentago_ai import EasyAI, MediumAI, HardAI


class Tournament:
    def __init__(self):
        self.results = []

    def run_match(self, ai1, ai2, num_games=50):
        stats = {ai1.name: 0, ai2.name: 0, 'draws': 0}

        for i in range(num_games):
            game = PentagoGame()

            # alternate colours
            if i % 2 == 0:
                players = {'B': ai1, 'W': ai2}
            else:
                players = {'B': ai2, 'W': ai1}

            for symbol, ai in players.items():
                ai.player = symbol
                ai.opponent = 'W' if symbol == 'B' else 'B'

            # play one game
            while not game.game_over:
                current = players[game.current_player]
                move = current.get_move(game)
                if not move:
                    break
                game.make_move(*move)

            # record result
            if game.winner:
                stats[players[game.winner].name] += 1
            else:
                stats['draws'] += 1

        self.results.append({
            'matchup': f"{ai1.name} vs {ai2.name}",
            'stats': stats
        })
        return self.results[-1]

    def full_tournament(self, num_games=50):
        ais = [EasyAI('B'), MediumAI('B'), HardAI('B')]
        print()
        print("╔" + "═"*44 + "╗")
        print(f"║  Pentago AI Tournament: {num_games} games per matchup  ║")
        print("╚" + "═"*44 + "╝\n")

        for i in range(len(ais)):
            for j in range(i + 1, len(ais)):
                ai1, ai2 = ais[i], ais[j]
                print(f"── {ai1.name} vs {ai2.name} ──")
                res = self.run_match(ai1, ai2, num_games)
                stats = res['stats']

                win1, win2, draw = stats[ai1.name], stats[ai2.name], stats['draws']
                p1 = win1 / num_games * 100
                p2 = win2 / num_games * 100
                pd = draw / num_games * 100

                print(f"  Wins:    {ai1.name:<12}{win1}  ({p1:.1f}%)")
                print(f"           {ai2.name:<12}{win2}  ({p2:.1f}%)")
                print(f"  Draws:   {draw}  ({pd:.1f}%)\n")

        return self.results


if __name__ == '__main__':
    try:
        inp = input("Enter number of games per matchup [default 50]: ")
        ng = int(inp) if inp.isdigit() and int(inp) > 0 else 50
    except Exception:
        ng = 50
    Tournament().full_tournament(ng)
