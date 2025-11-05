# Tic Tac Toe — Minimax (corrected)
import math

# Function to print the Tic Tac Toe board
def print_board(board):
    for i, row in enumerate(board):
        print(" " + " | ".join(row))
        if i < 2:
            print("---+---+---")

# Check if there are moves remaining on the board
def is_moves_left(board):
    for row in board:
        if " " in row:
            return True
    return False

# Evaluation function to check winner
def evaluate(board):
    # Check rows for winner
    for r in range(3):
        if board[r][0] == board[r][1] == board[r][2] and board[r][0] != " ":
            return 10 if board[r][0] == "X" else -10

    # Check columns for winner
    for c in range(3):
        if board[0][c] == board[1][c] == board[2][c] and board[0][c] != " ":
            return 10 if board[0][c] == "X" else -10

    # Check diagonals for winner
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != " ":
        return 10 if board[0][0] == "X" else -10

    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != " ":
        return 10 if board[0][2] == "X" else -10

    # No winner
    return 0

# Minimax function
def minimax(board, depth, is_maximizing):
    score = evaluate(board)

    # If Maximizer (X) has won the game, return evaluated score minus depth
    if score == 10:
        return score - depth  # prefer faster wins

    # If Minimizer (O) has won, return evaluated score plus depth
    if score == -10:
        return score + depth  # prefer slower losses

    # If no more moves and no winner, it's a draw
    if not is_moves_left(board):
        return 0

    if is_maximizing:
        best = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "X"
                    val = minimax(board, depth + 1, False)
                    board[i][j] = " "
                    best = max(best, val)
        return best
    else:
        best = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "O"
                    val = minimax(board, depth + 1, True)
                    board[i][j] = " "
                    best = min(best, val)
        return best

# Function to find the best move for AI (X)
def find_best_move(board):
    best_val = -math.inf
    best_move = (-1, -1)

    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "X"
                move_val = minimax(board, 0, False)
                board[i][j] = " "

                if move_val > best_val:
                    best_move = (i, j)
                    best_val = move_val

    return best_move

# Driver / example usage
if __name__ == "__main__":
    board = [
        ["X", "O", "X"],
        ["O", "X", " "],
        [" ", " ", "O"]
    ]

    print("Current Board:")
    print_board(board)

    best_move = find_best_move(board)
    if best_move != (-1, -1):
        print(f"\nThe best move for X is: Row = {best_move[0]}, Column = {best_move[1]}")
    else:
        print("\nNo moves left — game is a draw or finished.")
