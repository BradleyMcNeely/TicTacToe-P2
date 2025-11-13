import random

def initialize_board(board):
    for space in range(len(board)):
        board[space] = str(space)

def print_board(board):
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("---------")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("---------")
    print(board[6] + " | " + board[7] + " | " + board[8])

def check_winner(board):
    
    for i in range(0, 9, 3):
        if board[i] == board[i+1] == board[i+2] and board[i] in ['X', 'O']:
            return board[i]
   
    for i in range(3):
        if board[i] == board[i+3] == board[i+6] and board[i] in ['X', 'O']:
            return board[i]
    
    if board[0] == board[4] == board[8] and board[0] in ['X', 'O']:
        return board[0]
    if board[2] == board[4] == board[6] and board[2] in ['X', 'O']:
        return board[2]
    return None



def player_move(board):
    while True:
        try:
            playerinput = int(input("Enter the index (0-8): "))
            if playerinput in range(9) and board[playerinput] not in ['X', 'O']:
                return playerinput
            else:
                print("INVALID or spot taken")
        except ValueError:
            print("Please enter a number")

def make_move(board, index, player):
    if player == 1:
        board[index] = "X"
    elif player == 2:
        board[index] = "O"

def computer_move(board):
    available = [i for i in range(9) if board[i] not in ['X', 'O']]
    if available:
        best_score = -float('inf')
        best_move = None
        for move in available:
            board[move] = 'O'  # Computer is 'O'
            score = minimax(board, 0, False)
            board[move] = str(move)  # Undo move
            if score > best_score:
                best_score = score
                best_move = move
        print("computer chose spot " + str(best_move))
        return best_move
    return None

def minimax(board, depth, is_maximizing):
    winner = check_winner(board)
    if winner == 'O':
        return 1
    elif winner == 'X':
        return -1
    elif all(cell in ['X', 'O'] for cell in board):
        return 0

    if is_maximizing:
        best_score = -float('inf')
        for i in range(9):
            if board[i] not in ['X', 'O']:
                board[i] = 'O'
                score = minimax(board, depth + 1, False)
                board[i] = str(i)
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = float('inf')
        for i in range(9):
            if board[i] not in ['X', 'O']:
                board[i] = 'X'
                score = minimax(board, depth + 1, True)
                board[i] = str(i)
                best_score = min(score, best_score)
        return best_score

def main():
    board = [0] * 9
    initialize_board(board)
    print_board(board)
    current_player = 1  
    while True:
       
        index = player_move(board)
        make_move(board, index, current_player)
        print_board(board)
        winner = check_winner(board)
        if winner:
            print(f"{winner} wins!")
            break
        if all(cell in ['X', 'O'] for cell in board):
            print("It's a tie!")
            break
   
        current_player = 2
        index = computer_move(board)
        if index is not None:
            make_move(board, index, current_player)
            print_board(board)
            winner = check_winner(board)
            if winner:
                print(f"{winner} wins!")
                break
            if all(cell in ['X', 'O'] for cell in board):
                print("It's a tie!")
                break
        current_player = 1

if __name__ == "__main__":
    main()


