import random

# ANSI color codes
COLORS = {
    "red": "\033[91m",
    "green": "\033[92m",
    "blue": "\033[94m",
    "yellow": "\033[93m",
    "underline": "\033[4m",
    "end": "\033[0m",
}

def color_text(text, color: str = "underline"):
    """Return colored text, defaulting safely if color isn't found."""
    return f"{COLORS.get(color, COLORS['end'])}{text}{COLORS['end']}"

def print_board(board):
    """Print the current game board with colors."""
    print("\n")
    for i in range(0, 9, 3):
        print(f" {color_text(board[i], 'blue')} | {color_text(board[i+1], 'blue')} | {color_text(board[i+2], 'blue')} ")
        if i < 6:
            print("-----------")
    print("\n")

def check_winner(board):
    """Check for a winner or tie."""
    for i in range(0, 9, 3):  # Rows
        if board[i] == board[i+1] == board[i+2] != " ":
            return board[i]

    for i in range(3):  # Columns
        if board[i] == board[i+3] == board[i+6] != " ":
            return board[i]

    if board[0] == board[4] == board[8] != " " or board[2] == board[4] == board[6] != " ":
        return board[4]

    return "Tie" if " " not in board else None

def player_move(board):
    """Get player's move."""
    while True:
        try:
            move = int(input(color_text("Enter your move (1-9): ", "yellow"))) - 1
            if 0 <= move <= 8 and board[move] == " ":
                return move
            print(color_text("Invalid move. Try again.", "red"))
        except ValueError:
            print(color_text("Please enter a number between 1 and 9.", "red"))

def easy_ai_move(board):
    """AI picks a random move."""
    return random.choice([i for i, spot in enumerate(board) if spot == " "])

def normal_ai_move(board, ai_symbol):
    """AI makes strategic moves first, before defaulting to random."""
    player_symbol = "O" if ai_symbol == "X" else "X"
    
    for i in range(9):  # Check for winning move
        if board[i] == " ":
            board[i] = ai_symbol
            if check_winner(board) == ai_symbol:
                return i
            board[i] = " "

    for i in range(9):  # Block player's winning move
        if board[i] == " ":
            board[i] = player_symbol
            if check_winner(board) == player_symbol:
                return i
            board[i] = " "

    return easy_ai_move(board) if board[4] != " " else 4

def hard_ai_move(board, ai_symbol):
    """AI using minimax algorithm."""
    player_symbol = "O" if ai_symbol == "X" else "X"

    def minimax(board, is_maximizing):
        result = check_winner(board)
        if result == ai_symbol:
            return 1
        if result == player_symbol:
            return -1
        if result == "Tie":
            return 0
        
        best_score = -float("inf") if is_maximizing else float("inf")
        for i in range(9):
            if board[i] == " ":
                board[i] = ai_symbol if is_maximizing else player_symbol
                score = minimax(board, not is_maximizing)
                board[i] = " "
                best_score = max(score, best_score) if is_maximizing else min(score, best_score)
        return best_score

    best_move = max((i for i in range(9) if board[i] == " "), key=lambda i: minimax(board, False))
    return best_move

def choose_difficulty():
    """Let player choose game difficulty."""
    print(color_text("\nChoose difficulty level:", "red"))
    print(color_text("1. Easy", "green"))
    print(color_text("2. Normal", "yellow"))
    print(color_text("3. Hard", "red"))
    
    while True:
        try:
            choice = int(input(color_text("Enter your choice (1-3): ", "")))
            if 1 <= choice <= 3:
                return choice
            print(color_text("Please enter a number between 1 and 3.", "red"))
        except ValueError:
            print(color_text("Please enter a valid number.", "red"))

def play_game():
    """Main game loop."""
    print(color_text("\nWelcome to Tic Tac Toe!", "red"))
    print(color_text("=====================", "blue"))
    
    difficulty = choose_difficulty()
    board = [" " for _ in range(9)]

    player_symbol = input(color_text("\nChoose X or O (X goes first): ", "")).upper()
    while player_symbol not in ["X", "O"]:
        player_symbol = input(color_text("Invalid choice. Choose X or O: ", "red")).upper()

    ai_symbol = "O" if player_symbol == "X" else "X"
    current_player = "X"

    print_board(board)

    while True:
        move = player_move(board) if current_player == player_symbol else (
            easy_ai_move(board) if difficulty == 1 else normal_ai_move(board, ai_symbol) if difficulty == 2 else hard_ai_move(board, ai_symbol)
        )

        board[move] = current_player
        print_board(board)

        winner = check_winner(board)
        if winner:
            if winner == "Tie":
                print(color_text("\nIt's a tie!", "blue"))
            elif winner == player_symbol:
                print(color_text("\nCongratulations! You won! 🎉", "green"))
            else:
                print(color_text("\nAI wins! 😢", "red"))
            break

        current_player = "O" if current_player == "X" else "X"

    if input(color_text("\nDo you want to play again? (y/n): ", "end")).lower() == "y":
        play_game()
    else:
        print(color_text("\nThanks for playing! Goodbye! 👋\n", "blue"))

if __name__ == "__main__":
    play_game()