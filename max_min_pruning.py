board = [' ' for _ in range(9)]


def print_board(board):
    for i in range(3):
        print(board[i*3] + '|' + board[i*3+1] + '|' + board[i*3+2])
        if i < 2:
            print('-+-+-')
    print()


def check_winner(board):

    wins = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8], 
        [0,4,8], [2,4,6]            
    ]

    for a,b,c in wins:
        if board[a] == board[b] == board[c] != ' ':
            return board[a]
        return 'Tie'
    return None

# Minimax algorithm
def minimax(board, depth, is_maximizing, alpha, beta):
    winner = check_winner(board)
    if winner == "O":
        return 1
    elif winner == "X":
        return -1
    elif winner == "Tie":
        return 0

    if is_maximizing:
        best_score = -float("inf")
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, depth + 1, False, alpha, beta)
                board[i] = " "
                best_score = max(best_score, score)
                alpha = max(alpha, best_score)

                if beta <= alpha:
                    break
        return best_score

    else:
        best_score = float("inf")
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, depth + 1, True, alpha, beta)
                board[i] = " "
                best_score = min(best_score, score)
                beta = min(beta, best_score)

                if beta <= alpha:
                    break
        return best_score

def best_move(board):
    best_score = -float("inf")
    move = -1
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False, -float("inf"), float("inf"))
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    board[move] = "O"


#game loop
while True:
    print_board(board)
    
    winner_check = check_winner(board)
    if winner_check:
        print(f"Game Over! Winner: {winner_check}")
        break
    
    # Human turn
    human_move = int(input("Enter your move (0-8): "))
    if board[human_move] == ' ':
        board[human_move] = 'X'
    else:
        print("Invalid move!")
        continue
    
    winner_check = check_winner(board)
    if winner_check:
        print(f"Game Over! Winner: {winner_check}")
        break

    best_move(board)