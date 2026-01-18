import tkinter as tk
from tkinter import messagebox

def check_winner(board, player):
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):  # Check rows
            return True
        if all(board[j][i] == player for j in range(3)):  # Check columns
            return True
    if all(board[i][i] == player for i in range(3)):  # Check main diagonal
        return True
    if all(board[i][2 - i] == player for i in range(3)):  # Check anti-diagonal
        return True
    return False

def is_board_full(board):
    return all(cell != '' for row in board for cell in row)

def get_best_move(board):
    for i in range(3):
        for j in range(3):
            if board[i][j] == '':
                return i, j
    return -1, -1

def on_click(row, col):
    global current_player, board, buttons

    if board[row][col] == '':
        board[row][col] = current_player
        buttons[row][col].config(text=current_player, state="disabled")

        if check_winner(board, current_player):
            messagebox.showinfo("Game Over", f"Player {current_player} wins!")
            reset_game()
            return
        elif is_board_full(board):
            messagebox.showinfo("Game Over", "It's a draw!")
            reset_game()
            return

        current_player = 'O' if current_player == 'X' else 'X'

        if current_player == 'O':  # AI's turn
            ai_move()

def ai_move():
    global current_player, board, buttons

    row, col = get_best_move(board)
    if row != -1 and col != -1:
        board[row][col] = current_player
        buttons[row][col].config(text=current_player, state="disabled")

        if check_winner(board, current_player):
            messagebox.showinfo("Game Over", f"Player {current_player} wins!")
            reset_game()
            return
        elif is_board_full(board):
            messagebox.showinfo("Game Over", "It's a draw!")
            reset_game()
            return

        current_player = 'X'

def reset_game():
    global board, buttons, current_player

    board = [['' for _ in range(3)] for _ in range(3)]
    current_player = 'X'

    for i in range(3):
        for j in range(3):
            buttons[i][j].config(text='', state="normal")

# Initialize the game
root = tk.Tk()
root.title("Tic-Tac-Toe")

board = [['' for _ in range(3)] for _ in range(3)]
current_player = 'X'

buttons = [[None for _ in range(3)] for _ in range(3)]

for i in range(3):
    for j in range(3):
        buttons[i][j] = tk.Button(root, text='', font=('Arial', 24), width=5, height=2,
                                  command=lambda row=i, col=j: on_click(row, col))
        buttons[i][j].grid(row=i, column=j)

reset_button = tk.Button(root, text="Reset", font=('Arial', 14), command=reset_game)
reset_button.grid(row=3, column=0, columnspan=3)

root.mainloop()