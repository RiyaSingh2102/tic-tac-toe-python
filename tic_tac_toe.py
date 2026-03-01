# Create board
board = [" "] * 9

# Function to print board
def print_board():
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])

# Function to check winner
def check_winner():
    # Rows
    if board[0] == board[1] == board[2] != " ":
        return True
    if board[3] == board[4] == board[5] != " ":
        return True
    if board[6] == board[7] == board[8] != " ":
        return True

    # Columns
    if board[0] == board[3] == board[6] != " ":
        return True
    if board[1] == board[4] == board[7] != " ":
        return True
    if board[2] == board[5] == board[8] != " ":
        return True

    # Diagonals
    if board[0] == board[4] == board[8] != " ":
        return True
    if board[2] == board[4] == board[6] != " ":
        return True

    return False


# Start game
current_player = "X"

while True:
    print_board()

    position = int(input("Choose position (1-9): ")) - 1

    if board[position] == " ":
        board[position] = current_player
    else:
        print("Position already taken!")
        continue

    # Check winner
    if check_winner():
        print_board()
        print(current_player + " wins!")
        break

    # Check draw
    if " " not in board:
        print_board()
        print("It's a draw!")
        break

    # Switch player
    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"