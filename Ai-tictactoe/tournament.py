# tournament.py
import time
from game import UltimateTicTacToe
from ai import EasyAI, MediumAI, HardAI

class Tournament:
    def __init__(self):
        self.results = {}
        self.performance_stats = {}

    def run_match(self, ai1, ai2, num_games=10):
        results = {ai1.name: 0, ai2.name: 0, 'draws': 0}
        total_moves_ai1 = total_moves_ai2 = 0
        total_score_ai1 = total_score_ai2 = 0
        move_count_ai1 = move_count_ai2 = 0
        start_time = time.time()

        for game_num in range(num_games):
            game = UltimateTicTacToe()
            # alternate who is X/O
            if game_num % 2 == 0:
                players = {'X': ai1, 'O': ai2}
            else:
                players = {'X': ai2, 'O': ai1}

            # set symbols
            for sym, ai in players.items():
                ai.player = sym
                ai.opponent = 'O' if sym=='X' else 'X'

            while not game.game_over:
                current = players[game.current_player]
                move = current.get_move(game)
                if move is None:
                    break

                # tally moves evaluated
                if current is ai1:
                    total_moves_ai1 += current.moves_evaluated
                else:
                    total_moves_ai2 += current.moves_evaluated

                # tally last_score
                if current.last_score is not None:
                    if current is ai1:
                        total_score_ai1 += current.last_score
                        move_count_ai1   += 1
                    else:
                        total_score_ai2 += current.last_score
                        move_count_ai2   += 1

                game.make_move(*move)

            winner = game.get_winner()
            if winner:
                winner_ai = players[winner]
                results[winner_ai.name] += 1
            else:
                results['draws'] += 1

        total_time = time.time() - start_time
        perf = {
            'total_time': total_time,
            'avg_time_per_game': total_time / num_games,
            'ai1_avg_moves_evaluated': total_moves_ai1 / num_games,
            'ai2_avg_moves_evaluated': total_moves_ai2 / num_games,
            'ai1_avg_score_per_move': (total_score_ai1 / move_count_ai1) if move_count_ai1 else 0,
            'ai2_avg_score_per_move': (total_score_ai2 / move_count_ai2) if move_count_ai2 else 0,
        }
        return results, perf

    def full_tournament(self, num_games=10):
        ais = [ EasyAI('X'), MediumAI('O'), HardAI('X') ]
        print(f"\n=== Running tournament with {num_games} games per matchup ===\n")
        all_results = []

        for i in range(len(ais)):
            for j in range(i+1, len(ais)):
                ai1, ai2 = ais[i], ais[j]
                print(f"Match: {ai1.name} vs {ai2.name}")
                match_results, perf = self.run_match(ai1, ai2, num_games)

                win1 = match_results[ai1.name]
                win2 = match_results[ai2.name]
                draw = match_results['draws']
                print("Results:")
                print(f"  {ai1.name} wins: {win1} ({win1/num_games*100:.1f}%)")
                print(f"  {ai2.name} wins: {win2} ({win2/num_games*100:.1f}%)")
                print(f"  Draws: {draw} ({draw/num_games*100:.1f}%)")

                print("Performance:")
                print(f"  Total time: {perf['total_time']:.2f}s")
                print(f"  Avg time per game: {perf['avg_time_per_game']:.4f}s")
                print(f"  {ai1.name} avg moves evaluated: {perf['ai1_avg_moves_evaluated']:.1f}")
                print(f"  {ai2.name} avg moves evaluated: {perf['ai2_avg_moves_evaluated']:.1f}")
                print(f"  {ai1.name} avg score per move: {perf['ai1_avg_score_per_move']:.2f}")
                print(f"  {ai2.name} avg score per move: {perf['ai2_avg_score_per_move']:.2f}\n")

                all_results.append({
                    'matchup': f"{ai1.name} vs {ai2.name}",
                    'results': match_results,
                    'performance': perf
                })

        return all_results

def main_menu():
    from game import human_vs_human, human_vs_ai
    from ai import EasyAI, MediumAI, HardAI

    print("\n=== Ultimate Tic Tac Toe AI Project ===")
    print("1. Human vs Human")
    print("2. Human vs Easy AI")
    print("3. Human vs Medium AI")
    print("4. Human vs Hard AI")
    print("5. Run AI Tournament")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")
    if choice == '1':
        human_vs_human()
    elif choice == '2':
        human_vs_ai(EasyAI('O'))
    elif choice == '3':
        human_vs_ai(MediumAI('O'))
    elif choice == '4':
        human_vs_ai(HardAI('O'))
    elif choice == '5':
        games = int(input("Enter number of games per matchup (default 10): ") or 10)
        Tournament().full_tournament(games)
    elif choice == '6':
        print("Goodbye!")
        return
    else:
        print("Invalid choice. Please try again.")

    if choice != '6':
        input("\nPress Enter to return to main menu...")
        main_menu()

if __name__ == "__main__":
    main_menu()
