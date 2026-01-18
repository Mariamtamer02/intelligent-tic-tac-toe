def display_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def validate_input(user_input, board):
    if user_input.isdigit():
        move = int(user_input)
        if 0 <= move < 9 and board[move // 3][move % 3] == '':
            return move
    return None

def get_user_input(board):
    user_input = input("Enter your move (0-8): ")
    move = validate_input(user_input, board)
    while move is None:
        print("Invalid input. Please try again.")
        user_input = input("Enter your move (0-8): ")
        move = validate_input(user_input, board)
    return move