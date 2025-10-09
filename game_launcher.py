"""
AI Games Launcher - Enhanced GUI with Modern Design
Place this file in the parent directory containing ai-othello, ai-pentago, and ai-tictactoe folders
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os
from pathlib import Path
import math


class GameLauncherGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AI Games Launcher")
        self.root.geometry("900x700")
        self.root.resizable(False, False)
        
        # Modern color scheme
        self.colors = {
            "bg": "#0f0f1e",
            "card": "#1a1a2e",
            "card_hover": "#16213e",
            "accent1": "#00d4ff",
            "accent2": "#ff006e",
            "accent3": "#8338ec",
            "text": "#ffffff",
            "text_muted": "#a0aec0",
            "button": "#00d4ff",
            "button_hover": "#00f7ff"
        }
        
        self.root.configure(bg=self.colors["bg"])
        
        # Animation state
        self.animation_states = {}
        
        self.setup_game_paths()
        self.create_widgets()
        
    def setup_game_paths(self):
        """Setup import paths for each game"""
        current_dir = Path(__file__).parent
        self.othello_path = current_dir / "ai-othello"
        self.pentago_path = current_dir / "ai-pentago"
        self.tictactoe_path = current_dir / "ai-tictactoe"
        
    def create_widgets(self):
        # Background gradient effect using frames
        top_accent = tk.Frame(self.root, bg=self.colors["accent1"], height=2)
        top_accent.pack(fill=tk.X)
        
        # Main container with padding
        main_container = tk.Frame(self.root, bg=self.colors["bg"])
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header section
        self.create_header(main_container)
        
        # Games container
        games_frame = tk.Frame(main_container, bg=self.colors["bg"])
        games_frame.pack(fill=tk.BOTH, expand=True, pady=30)
        
        # Game cards with enhanced styling
        games = [
            {
                "title": " OTHELLO",
                "desc": "Classic strategy board game",
                "folder": "ai-othello",
                "color": "#ff006e",
                "command": self.launch_othello
            },
            {
                "title": " PENTAGO",
                "desc": "Rotate to win strategy game",
                "folder": "ai-pentago",
                "color": "#00d4ff",
                "command": self.launch_pentago
            },
            {
                "title": " ULTIMATE TIC-TAC-TOE",
                "desc": "Multi-level tic-tac-toe challenge",
                "folder": "ai-tictactoe",
                "color": "#8338ec",
                "command": self.launch_tictactoe
            }
        ]
        
        for i, game in enumerate(games):
            self.create_enhanced_card(games_frame, game, i)
        
        # Footer
        self.create_footer(main_container)
        
    def create_header(self, parent):
        """Create an enhanced header"""
        header = tk.Frame(parent, bg=self.colors["bg"])
        header.pack(fill=tk.X, pady=(0, 20))
        
        title = tk.Label(
            header,
            text=" AI GAMES LAUNCHER",
            font=("Helvetica", 36, "bold"),
            bg=self.colors["bg"],
            fg=self.colors["accent1"]
        )
        title.pack()
        
        subtitle = tk.Label(
            header,
            text="Made using Minimax Algorithm • Select a Game to Begin",
            font=("Helvetica", 11),
            bg=self.colors["bg"],
            fg=self.colors["text_muted"]
        )
        subtitle.pack(pady=(10, 0))
        
    def create_enhanced_card(self, parent, game, index):
        """Create an enhanced game card with hover effects"""
        card_frame = tk.Frame(parent, bg=self.colors["card"], highlightthickness=0)
        card_frame.pack(fill=tk.X, pady=15)
        
        # Left border accent
        border = tk.Frame(card_frame, bg=game["color"], width=4)
        border.pack(side=tk.LEFT, fill=tk.Y)
        
        # Content frame
        content = tk.Frame(card_frame, bg=self.colors["card"])
        content.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=25, pady=20)
        
        # Game title
        title = tk.Label(
            content,
            text=game["title"],
            font=("Helvetica", 18, "bold"),
            bg=self.colors["card"],
            fg=self.colors["text"]
        )
        title.pack(anchor="w")
        
        # Description
        desc = tk.Label(
            content,
            text=game["desc"],
            font=("Helvetica", 10),
            bg=self.colors["card"],
            fg=self.colors["text_muted"]
        )
        desc.pack(anchor="w", pady=(5, 0))
        
        # Folder path
        path = tk.Label(
            content,
            text=f"📁 {game['folder']}",
            font=("Helvetica", 9),
            bg=self.colors["card"],
            fg="#666"
        )
        path.pack(anchor="w", pady=(8, 0))
        
        # Button frame
        button_frame = tk.Frame(card_frame, bg=self.colors["card"])
        button_frame.pack(side=tk.RIGHT, padx=25, pady=20)
        
        # Play button with custom styling
        play_btn = tk.Button(
            button_frame,
            text="▶ PLAY",
            font=("Helvetica", 11, "bold"),
            bg=game["color"],
            fg=self.colors["bg"],
            activebackground=self.colors["button_hover"],
            activeforeground=self.colors["bg"],
            cursor="hand2",
            command=game["command"],
            width=14,
            height=2,
            relief=tk.FLAT,
            bd=0
        )
        play_btn.pack()
        
        # Enhanced hover effects
        def on_enter(e):
            card_frame.config(bg=self.colors["card_hover"])
            content.config(bg=self.colors["card_hover"])
            border.config(bg=self.lighten_color(game["color"]))
            play_btn.config(bg=self.lighten_color(game["color"]))
        
        def on_leave(e):
            card_frame.config(bg=self.colors["card"])
            content.config(bg=self.colors["card"])
            border.config(bg=game["color"])
            play_btn.config(bg=game["color"])
        
        for widget in [card_frame, content, title, desc, path, border]:
            widget.bind("<Enter>", on_enter)
            widget.bind("<Leave>", on_leave)
        
    def create_footer(self, parent):
        """Create footer with additional info"""
        footer = tk.Frame(parent, bg=self.colors["bg"])
        footer.pack(fill=tk.X, pady=(20, 0))
        
        separator = tk.Frame(footer, bg=self.colors["accent1"], height=1)
        separator.pack(fill=tk.X, pady=(0, 15))
        
        footer_text = tk.Label(
            footer,
            text="Minimax Heuristic AI • Tournament Support • Multi-Difficulty Levels",
            font=("Helvetica", 9),
            bg=self.colors["bg"],
            fg=self.colors["text_muted"]
        )
        footer_text.pack()
        
    def lighten_color(self, hex_color):
        """Lighten a hex color"""
        hex_color = hex_color.lstrip('#')
        r, g, b = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        r = min(255, int(r * 1.3))
        g = min(255, int(g * 1.3))
        b = min(255, int(b * 1.3))
        return f"#{r:02x}{g:02x}{b:02x}"
        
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
        """Enhanced game menu launcher"""
        if not game_path.exists():
            messagebox.showerror(
                "Error",
                f"Game folder not found: {game_path}\n\n"
                f"Please ensure the folder exists in the same directory as this launcher."
            )
            return
        
        if str(game_path) not in sys.path:
            sys.path.insert(0, str(game_path))
        
        try:
            game_mod = __import__(game_module)
            ai_mod = __import__(ai_module)
            tournament_mod = __import__(tournament_module)
            
            menu_window = tk.Toplevel(self.root)
            menu_window.title(f"{game_name} - Game Mode Selection")
            menu_window.geometry("550x650")
            menu_window.configure(bg=self.colors["bg"])
            menu_window.resizable(False, False)
            
            # Top accent bar
            top_bar = tk.Frame(menu_window, bg=self.colors["accent1"], height=3)
            top_bar.pack(fill=tk.X)
            
            # Title
            title = tk.Label(
                menu_window,
                text=f"🎮 {game_name.upper()}",
                font=("Helvetica", 28, "bold"),
                bg=self.colors["bg"],
                fg=self.colors["accent1"]
            )
            title.pack(pady=25)
            
            subtitle = tk.Label(
                menu_window,
                text="Select Game Mode",
                font=("Helvetica", 11),
                bg=self.colors["bg"],
                fg=self.colors["text_muted"]
            )
            subtitle.pack(pady=(0, 20))
            
            # Modes container
            modes_container = tk.Frame(menu_window, bg=self.colors["bg"])
            modes_container.pack(fill=tk.BOTH, expand=True, padx=30)
            
            modes = [
                ("👥 Human vs Human", lambda: self.start_game(game_mod.human_vs_human, menu_window)),
                ("🤖 Human vs Easy AI", lambda: self.start_game_vs_ai(game_mod.human_vs_ai, ai_mod.EasyAI, menu_window)),
                ("🤖 Human vs Medium AI", lambda: self.start_game_vs_ai(game_mod.human_vs_ai, ai_mod.MediumAI, menu_window)),
                ("🤖 Human vs Hard AI", lambda: self.start_game_vs_ai(game_mod.human_vs_ai, ai_mod.HardAI, menu_window)),
                ("🏆 Run AI Tournament", lambda: self.start_tournament(tournament_mod.Tournament, menu_window))
            ]
            
            for i, (mode_name, command) in enumerate(modes):
                self.create_mode_button(modes_container, mode_name, command, i)
            
            # Back button
            back_frame = tk.Frame(menu_window, bg=self.colors["bg"])
            back_frame.pack(fill=tk.X, padx=30, pady=20)
            
            back_btn = tk.Button(
                back_frame,
                text="◀ Back to Main Menu",
                font=("Helvetica", 10),
                bg=self.colors["card"],
                fg=self.colors["text_muted"],
                activebackground=self.colors["card_hover"],
                cursor="hand2",
                command=menu_window.destroy,
                relief=tk.FLAT,
                bd=0,
                width=40,
                height=2
            )
            back_btn.pack()
            
        except Exception as e:
            messagebox.showerror(
                "Import Error",
                f"Failed to load {game_name}:\n{str(e)}\n\n"
                f"Please ensure all required game files are present."
            )
    
    def create_mode_button(self, parent, text, command, index):
        """Create mode selection button with styling"""
        btn = tk.Button(
            parent,
            text=text,
            font=("Helvetica", 12, "bold"),
            bg=self.colors["card"],
            fg=self.colors["text"],
            activebackground=self.colors["accent1"],
            activeforeground=self.colors["bg"],
            cursor="hand2",
            command=command,
            relief=tk.FLAT,
            bd=0,
            height=2
        )
        btn.pack(fill=tk.X, pady=10)
        
        def on_enter(e):
            btn.config(bg=self.colors["accent1"], fg=self.colors["bg"])
        
        def on_leave(e):
            btn.config(bg=self.colors["card"], fg=self.colors["text"])
        
        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
    
    def start_game(self, game_function, window):
        """Start a human vs human game"""
        window.withdraw()
        messagebox.showinfo(
            "🎮 Game Starting",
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
            "🤖 Game Starting",
            "The game will run in the console.\n"
            "Check your terminal window to play!"
        )
        try:
            ai_player = ai_class('W')
            game_function(ai_player)
        except Exception as e:
            messagebox.showerror("Game Error", f"An error occurred:\n{str(e)}")
        window.deiconify()
    
    def start_tournament(self, tournament_class, window):
        """Enhanced tournament dialog"""
        dialog = tk.Toplevel(window)
        dialog.title("Tournament Settings")
        dialog.geometry("400x300")
        dialog.configure(bg=self.colors["bg"])
        dialog.resizable(False, False)
        
        # Accent bar
        accent_bar = tk.Frame(dialog, bg=self.colors["accent3"], height=3)
        accent_bar.pack(fill=tk.X)
        
        tk.Label(
            dialog,
            text="🏆 TOURNAMENT SETTINGS",
            font=("Helvetica", 18, "bold"),
            bg=self.colors["bg"],
            fg=self.colors["accent3"]
        ).pack(pady=25)
        
        tk.Label(
            dialog,
            text="Games per Matchup:",
            font=("Helvetica", 11),
            bg=self.colors["bg"],
            fg=self.colors["text"]
        ).pack(pady=10)
        
        games_var = tk.StringVar(value="50")
        entry = tk.Entry(
            dialog,
            textvariable=games_var,
            font=("Helvetica", 14),
            justify="center",
            width=10,
            bg=self.colors["card"],
            fg=self.colors["accent3"],
            border=0,
            relief=tk.FLAT
        )
        entry.pack(pady=15)
        
        def run_tournament():
            try:
                num_games = int(games_var.get())
                if num_games <= 0:
                    raise ValueError
                dialog.destroy()
                window.withdraw()
                messagebox.showinfo(
                    "🏆 Tournament Starting",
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
            text="▶ START TOURNAMENT",
            font=("Helvetica", 12, "bold"),
            bg=self.colors["accent3"],
            fg=self.colors["bg"],
            activebackground=self.lighten_color(self.colors["accent3"]),
            command=run_tournament,
            relief=tk.FLAT,
            bd=0,
            height=2,
            cursor="hand2"
        ).pack(pady=20, padx=40, fill=tk.X)


def main():
    root = tk.Tk()
    app = GameLauncherGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()