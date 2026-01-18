def minimax(board, depth, is_maximizing):
    if check_winner(board, 'X'):
        return -10 + depth
    elif check_winner(board, 'O'):
        return 10 - depth
    elif is_board_full(board):
        return 0

    if is_maximizing:
        best_score = float('-inf')
        for move in get_available_moves(board):
            board[move] = 'O'  # AI's move
            score = minimax(board, depth + 1, False)
            board[move] = ''  # Undo move
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for move in get_available_moves(board):
            board[move] = 'X'  # Player's move
            score = minimax(board, depth + 1, True)
            board[move] = ''  # Undo move
            best_score = min(score, best_score)
        return best_score

def get_best_move(board):
    best_score = float('-inf')
    best_move = None
    for move in get_available_moves(board):
        board[move] = 'O'  # AI's move
        score = minimax(board, 0, False)
        board[move] = ''  # Undo move
        if score > best_score:
            best_score = score
            best_move = move
    return best_move

def check_winner(board, player):
    for i in range(3):
        if all([cell == player for cell in board[i]]):
            return True
        if all([board[j][i] == player for j in range(3)]):
            return True
    if all([board[i][i] == player for i in range(3)]) or all([board[i][2 - i] == player for i in range(3)]):
        return True
    return False

def is_board_full(board):
    return all(cell != '' for row in board for cell in row)

def get_available_moves(board):
    return [i for i in range(9) if board[i // 3][i % 3] == '']