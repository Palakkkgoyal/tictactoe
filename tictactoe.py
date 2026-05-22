import sys

# Define constants for the board pieces
AI = 'O'
HUMAN = 'X'
EMPTY = ' '

def print_board(board):
    """Prints the current state of the 3x3 Tic-Tac-Toe board."""
    print("\n")
    for i in range(3):
        print(f" {board[i*3]} | {board[i*3+1]} | {board[i*3+2]} ")
        if i < 2:
            print("-----------")
    print("\n")


def check_winner(board):
    """
    Checks the board for a winner.
    Returns 'O' if AI wins, 'X' if Human wins, 'Tie' if it's a draw, or None if ongoing.
    """
    # Winning combinations (3 rows, 3 columns, 2 diagonals)
    win_states = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]
    
    for combo in win_states:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] != EMPTY:
            return board[combo[0]]
            
    if EMPTY not in board:
        return 'Tie'
        
    return None


def minimax(board, is_maximizing):
    """
    Core Minimax algorithm implementation.
    Recursively evaluates all possible board states.
    """
    result = check_winner(board)
    
    # Base cases: Return static evaluation scores
    if result == AI:
        return 1
    if result == HUMAN:
        return -1
    if result == 'Tie':
        return 0

    if is_maximizing:
        best_score = -float('inf')
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = AI  # Simulate AI move
                score = minimax(board, False)
                board[i] = EMPTY  # Undo move
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = HUMAN  # Simulate Human move
                score = minimax(board, True)
                board[i] = EMPTY  # Undo move
                best_score = min(score, best_score)
        return best_score


def get_best_ai_move(board):
    """Iterates through empty cells to find the move with the highest Minimax score."""
    best_score = -float('inf')
    best_move = None
    
    for i in range(9):
        if board[i] == EMPTY:
            board[i] = AI
            score = minimax(board, False)
            board[i] = EMPTY
            if score > best_score:
                best_score = score
                best_move = i
    return best_move


def start_game():
    # Initialize an empty board represented as a list of 9 elements
    board = [EMPTY] * 9
    
    print("==================================================")
    print("             UNBEATABLE TIC-TAC-TOE AI            ")
    print("      Positions are numbered from 1 to 9          ")
    print("==================================================")
    print(" 1 | 2 | 3 ")
    print("-----------")
    print(" 4 | 5 | 6 ")
    print("-----------")
    print(" 7 | 8 | 9 ")
    print("==================================================")
    
    # Human plays 'X' and goes first; AI plays 'O'
    print_board(board)
    
    while True:
        # --- HUMAN TURN ---
        try:
            move_input = input("Your turn (1-9): ").strip()
            if move_input.lower() in ['exit', 'quit']:
                print("Thanks for playing!")
                break
                
            move = int(move_input) - 1
            if move < 0 or move > 8 or board[move] != EMPTY:
                print("Invalid move! Choose an empty spot between 1 and 9.")
                continue
        except ValueError:
            print("Please enter a valid number between 1 and 9.")
            continue
        except (KeyboardInterrupt, EOFError):
            print("\nGame aborted. Goodbye!")
            sys.exit()

        # Place Human token
        board[move] = HUMAN
        print_board(board)
        
        # Check game state after human moves
        game_status = check_winner(board)
        if game_status:
            handle_game_over(game_status)
            break

        # --- AI TURN ---
        print("AI is calculating the perfect move...")
        ai_move = get_best_ai_move(board)
        board[ai_move] = AI
        print_board(board)
        
        # Check game state after AI moves
        game_status = check_winner(board)
        if game_status:
            handle_game_over(game_status)
            break


def handle_game_over(status):
    if status == AI:
        print("Game Over: The AI wins! (As expected, it's unbeatable.)")
    elif status == HUMAN:
        print("Game Over: You won! (This shouldn't happen if Minimax is flawless.)")
    else:
        print("Game Over: It's a draw/tie!")


if __name__ == "__main__":
    start_game()
    