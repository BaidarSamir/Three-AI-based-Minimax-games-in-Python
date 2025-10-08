# main.py
from pentago_game import human_vs_human, human_vs_ai
from pentago_ai import EasyAI, MediumAI, HardAI
from pentago_tournament import Tournament


def main_menu():
    print()
    print("╔════════════════════════════════╗")
    print("║    🎲 Pentago AI Project 🎲     ║")
    print("╠════════════════════════════════╣")
    print("║ [1] 🤝  Human vs Human          ║")
    print("║ [2] 🤖  Human vs Easy AI        ║")
    print("║ [3] 🤖  Human vs Medium AI      ║")
    print("║ [4] 🤖  Human vs Hard AI        ║")
    print("║ [5] 🏆  Run AI Tournament       ║")
    print("║ [6] 🚪  Exit                    ║")
    print("╚════════════════════════════════╝")
    choice = input("➤ Select an option [1-6]: ")

    if choice == '1':
        human_vs_human()
    elif choice == '2':
        human_vs_ai(EasyAI('W'))
    elif choice == '3':
        human_vs_ai(MediumAI('W'))
    elif choice == '4':
        human_vs_ai(HardAI('W'))
    elif choice == '5':
        games = input("➤ Number of games per matchup (default 50): ")
        games = int(games) if games.isdigit() and int(games) > 0 else 50
        Tournament().full_tournament(games)
    elif choice == '6':
        print("\nGoodbye! 👋\n")
        return
    else:
        print("\n⚠ Invalid choice. Please enter a number 1-6.\n")

    input("\nPress Enter to return to the main menu…")
    main_menu()


if __name__ == '__main__':
    main_menu()
