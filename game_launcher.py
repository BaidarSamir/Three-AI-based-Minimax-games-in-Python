"""
AI Games Launcher - Unified GUI for Othello, Pentago, and Ultimate Tic-Tac-Toe
Place this file in the parent directory containing ai-othello, ai-pentago, and ai-tictactoe folders
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os
from pathlib import Path


class GameLauncherGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 AI Games Launcher")
        self.root.geometry("700x550")
        self.root.resizable(False, False)
        
        # Set color scheme
        self.bg_color = "#1e1e2e"
        self.card_color = "#313244"
        self.accent_color = "#89b4fa"
        self.text_color = "#cdd6f4"
        self.button_color = "#74c7ec"
        
        self.root.configure(bg=self.bg_color)
        
        # Add paths for each game
        self.setup_game_paths()
        
        self.create_widgets()
        
    def setup_game_paths(self):
        """Setup import paths for each game"""
        current_dir = Path(__file__).parent
        self.othello_path = current_dir / "ai-othello"
        self.pentago_path = current_dir / "ai-pentago"
        self.tictactoe_path = current_dir / "ai-tictactoe"
        
    def create_widgets(self):
        # Title
        title_frame = tk.Frame(self.root, bg=self.bg_color)
        title_frame.pack(pady=30)
        
        title_label = tk.Label(
            title_frame,
            text="🎮 AI GAMES LAUNCHER",
            font=("Arial", 28, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="Minimax Heuristic AI • Choose Your Game",
            font=("Arial", 11),
            bg=self.bg_color,
            fg=self.text_color
        )
        subtitle_label.pack(pady=5)
        
        # Games container
        games_frame = tk.Frame(self.root, bg=self.bg_color)
        games_frame.pack(pady=20, padx=40)
        
        # Game cards
        games = [
            ("🔴 OTHELLO", "ai-othello", self.launch_othello),
            ("🎲 PENTAGO", "ai-pentago", self.launch_pentago),
            ("❌ ULTIMATE TIC-TAC-TOE", "ai-tictactoe", self.launch_tictactoe)
        ]
        
        for i, (title, folder, command) in enumerate(games):
            self.create_game_card(games_frame, title, folder, command, i)
        
        # Footer
        footer = tk.Label(
            self.root,
            text="Developed with Minimax Algorithm & Heuristic Evaluation",
            font=("Arial", 9),
            bg=self.bg_color,
            fg=self.text_color
        )
        footer.pack(side=tk.BOTTOM, pady=20)
        
    def create_game_card(self, parent, title, folder, command, index):
        """Create a game selection card"""
        card = tk.Frame(parent, bg=self.card_color, relief=tk.RAISED, bd=2)
        card.grid(row=index, column=0, pady=15, sticky="ew", padx=20)
        
        # Game title
        title_label = tk.Label(
            card,
            text=title,
            font=("Arial", 16, "bold"),
            bg=self.card_color,
            fg=self.text_color,
            anchor="w"
        )
        title_label.grid(row=0, column=0, padx=20, pady=(15, 5), sticky="w")
        
        # Game path
        path_label = tk.Label(
            card,
            text=f"📁 {folder}",
            font=("Arial", 9),
            bg=self.card_color,
            fg="#6c7086",
            anchor="w"
        )
        path_label.grid(row=1, column=0, padx=20, pady=(0, 15), sticky="w")
        
        # Buttons frame
        buttons_frame = tk.Frame(card, bg=self.card_color)
        buttons_frame.grid(row=0, column=1, rowspan=2, padx=20, pady=15)
        
        # Play button
        play_btn = tk.Button(
            buttons_frame,
            text="▶ PLAY",
            font=("Arial", 11, "bold"),
            bg=self.button_color,
            fg="#1e1e2e",
            activebackground="#89b4fa",
            cursor="hand2",
            command=command,
            width=12,
            height=2,
            relief=tk.FLAT
        )
        play_btn.pack()
        
        # Hover effects
        play_btn.bind("<Enter>", lambda e: play_btn.config(bg=self.accent_color))
        play_btn.bind("<Leave>", lambda e: play_btn.config(bg=self.button_color))
        
    def launch_othello(self):
        """Launch Othello game"""
        self.launch_game_menu(
            "Othello",
            self.othello_path,
            "othello_game",
            "ai_strategies",
            "tournament"
        )
        
    def launch_pentago(self):
        """Launch Pentago game"""
        self.launch_game_menu(
            "Pentago",
            self.pentago_path,
            "pentago_game",
            "pentago_ai",
            "pentago_tournament"
        )
        
    def launch_tictactoe(self):
        """Launch Ultimate Tic-Tac-Toe game"""
        self.launch_game_menu(
            "Ultimate Tic-Tac-Toe",
            self.tictactoe_path,
            "game",
            "ai",
            "tournament"
        )
    
    def launch_game_menu(self, game_name, game_path, game_module, ai_module, tournament_module):
        """Generic game menu launcher"""
        if not game_path.exists():
            messagebox.showerror(
                "Error",
                f"Game folder not found: {game_path}\n\n"
                f"Please ensure the folder exists in the same directory as this launcher."
            )
            return
        
        # Add game path to sys.path
        if str(game_path) not in sys.path:
            sys.path.insert(0, str(game_path))
        
        try:
            # Import modules dynamically
            game_mod = __import__(game_module)
            ai_mod = __import__(ai_module)
            tournament_mod = __import__(tournament_module)
            
            # Create game menu window
            menu_window = tk.Toplevel(self.root)
            menu_window.title(f"{game_name} - Game Mode Selection")
            menu_window.geometry("500x500")
            menu_window.configure(bg=self.bg_color)
            menu_window.resizable(False, False)
            
            # Title
            title = tk.Label(
                menu_window,
                text=f"🎮 {game_name.upper()}",
                font=("Arial", 24, "bold"),
                bg=self.bg_color,
                fg=self.accent_color
            )
            title.pack(pady=30)
            
            # Mode selection buttons
            modes = [
                ("👥 Human vs Human", lambda: self.start_game(game_mod.human_vs_human, menu_window)),
                ("🤖 Human vs Easy AI", lambda: self.start_game_vs_ai(game_mod.human_vs_ai, ai_mod.EasyAI, menu_window)),
                ("🤖 Human vs Medium AI", lambda: self.start_game_vs_ai(game_mod.human_vs_ai, ai_mod.MediumAI, menu_window)),
                ("🤖 Human vs Hard AI", lambda: self.start_game_vs_ai(game_mod.human_vs_ai, ai_mod.HardAI, menu_window)),
                ("🏆 Run AI Tournament", lambda: self.start_tournament(tournament_mod.Tournament, menu_window))
            ]
            
            for mode_name, command in modes:
                btn = tk.Button(
                    menu_window,
                    text=mode_name,
                    font=("Arial", 13, "bold"),
                    bg=self.card_color,
                    fg=self.text_color,
                    activebackground=self.button_color,
                    cursor="hand2",
                    command=command,
                    width=30,
                    height=2,
                    relief=tk.FLAT
                )
                btn.pack(pady=10, padx=40)
                
                # Hover effect
                btn.bind("<Enter>", lambda e, b=btn: b.config(bg=self.button_color, fg=self.bg_color))
                btn.bind("<Leave>", lambda e, b=btn: b.config(bg=self.card_color, fg=self.text_color))
            
            # Back button
            back_btn = tk.Button(
                menu_window,
                text="◀ Back to Main Menu",
                font=("Arial", 10),
                bg=self.bg_color,
                fg=self.text_color,
                activebackground=self.card_color,
                cursor="hand2",
                command=menu_window.destroy,
                relief=tk.FLAT
            )
            back_btn.pack(pady=20)
            
        except Exception as e:
            messagebox.showerror(
                "Import Error",
                f"Failed to load {game_name}:\n{str(e)}\n\n"
                f"Please ensure all required game files are present."
            )
    
    def start_game(self, game_function, window):
        """Start a human vs human game"""
        window.withdraw()
        messagebox.showinfo(
            "Game Starting",
            "The game will run in the console.\n"
            "Check your terminal window to play!"
        )
        try:
            game_function()
        except Exception as e:
            messagebox.showerror("Game Error", f"An error occurred:\n{str(e)}")
        window.deiconify()
    
    def start_game_vs_ai(self, game_function, ai_class, window):
        """Start a human vs AI game"""
        window.withdraw()
        messagebox.showinfo(
            "Game Starting",
            "The game will run in the console.\n"
            "Check your terminal window to play!"
        )
        try:
            ai_player = ai_class('W')  # AI plays as White/O
            game_function(ai_player)
        except Exception as e:
            messagebox.showerror("Game Error", f"An error occurred:\n{str(e)}")
        window.deiconify()
    
    def start_tournament(self, tournament_class, window):
        """Start AI tournament"""
        # Tournament settings dialog
        dialog = tk.Toplevel(window)
        dialog.title("Tournament Settings")
        dialog.geometry("350x200")
        dialog.configure(bg=self.bg_color)
        dialog.resizable(False, False)
        
        tk.Label(
            dialog,
            text="🏆 Tournament Settings",
            font=("Arial", 16, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        ).pack(pady=20)
        
        tk.Label(
            dialog,
            text="Number of games per matchup:",
            font=("Arial", 11),
            bg=self.bg_color,
            fg=self.text_color
        ).pack(pady=5)
        
        games_var = tk.StringVar(value="50")
        entry = tk.Entry(
            dialog,
            textvariable=games_var,
            font=("Arial", 12),
            justify="center",
            width=10
        )
        entry.pack(pady=10)
        
        def run_tournament():
            try:
                num_games = int(games_var.get())
                if num_games <= 0:
                    raise ValueError
                dialog.destroy()
                window.withdraw()
                messagebox.showinfo(
                    "Tournament Starting",
                    f"Running tournament with {num_games} games per matchup.\n"
                    "Check your terminal window for results!"
                )
                tournament = tournament_class()
                tournament.full_tournament(num_games)
                window.deiconify()
            except ValueError:
                messagebox.showerror("Invalid Input", "Please enter a valid positive number.")
        
        tk.Button(
            dialog,
            text="▶ Start Tournament",
            font=("Arial", 11, "bold"),
            bg=self.button_color,
            fg=self.bg_color,
            command=run_tournament,
            width=20,
            height=2,
            relief=tk.FLAT,
            cursor="hand2"
        ).pack(pady=15)


def main():
    root = tk.Tk()
    app = GameLauncherGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()