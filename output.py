import random
import time

def print_board(board, n):
    for row in board:
        print(" | ".join(row))
        if n == 3:
            print("-" * 9)
        if  n == 4:
            print("-" * 17)
        elif n == 5:
            print("-" * (n * n - (n // 2)))

def check_winner(board, player):
    for i in range(3):
        if all(cell == player for cell in board[i]):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True
    return False

def is_full(board):
    return all(cell in ['X', 'O5'] for row in board for cell in row)

def get_human_move(board):
    while True:
        try:
            move = int(input("Your move (1-9): "))
            if move < 1 or move > 9:
                print("Invalid move. Choose a number between 1 and 9.")
                continue
            row, col = (move - 1) // 3, (move - 1) % 3
            if board[row][col] in ['X', 'O']:
                print("That spot is already taken.")
                continue
            return row, col
        except ValueError:
            print("Please enter a valid number.")

def get_computer_move(board):
    empty_cells = [(r, c) for r in range(3) for c in range(3) if board[r][c] not in ['X', 'O']]
    return random.choice(empty_cells)

def play_game():
    n = int(input("How big do you want the borad to be? Please enter the number of rowns and columns (3/4/5): "))
    if n == 3: 
        board = [['1', '2', '3'], ['4', '5', '6'], ['7', '8', '9']]
    elif n == 4:
         board = [[' 1', ' 2', ' 3', ' 4'], ['05', '06', '07', '08'], ['09', '10', '11', '12'], ['13', '14', '15', '16']]
    elif n == 5:
         board = [['01', '02', '03', '04', '05'], ['06', '07', '08', '09', '10'], ['11', '12', '13', '14', '15'], ['16', '17', '18', '19', '20'], ['21', '22', '23', '24', '25']]
    else:
        print("Invalid size. Defaulting to 3x3.")
        board = [['1', '2', '3'], ['4', '5', '6'], ['7', '8', '9']]
    print_board(board, n)
    print("Welcome to Tic Tac Toe!")
    print("You are 'X'. Computer is 'O'.")
   

    while True:
        # Human move
        row, col = get_human_move(board)
        board[row][col] = 'X'
        print_board(board, n)
        if check_winner(board, 'X'):
            print("You win!")
            break
        if is_full(board):
            print("It's a draw!")
            break

        # Computer move
        print("Computer's turn...")
        time.sleep(3)
        print ("Computer is making a move...thinking hard...")
        time.sleep(2)
        print ("very hard...")
        time.sleep(2)
        row, col = get_computer_move(board)
        board[row][col] = 'O'
        print_board(board, n)
        if check_winner(board, 'O'):
            print("Computer wins!")
            break
        if is_full(board):
            print("It's a draw!")
            break

if __name__ == "__main__":
    play_game()
