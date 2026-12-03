
board = [" " for _ in range(9)]

def display_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()

def check_winner(player):
    winning_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for combination in winning_combinations:
        if all(board[i] == player for i in combination):
            return True

    return False

def play_game():
    current_player = "X"

    print("Welcome to Tic-Tac-Toe!")
    print("Choose a position from 1 to 9.")

    while True:
        display_board()

        try:
            position = int(input(f"Player {current_player}, choose a position (1-9): ")) - 1

            if position < 0 or position > 8:
                print("Please choose a number between 1 and 9.")
                continue

            if board[position] != " ":
                print("That position is already occupied!")
                continue

            board[position] = current_player

            if check_winner(current_player):
                display_board()
                print(f"Player {current_player} wins!")
                break

            if " " not in board:
                display_board()
                print("It's a draw!")
                break

            current_player = "O" if current_player == "X" else "X"

        except ValueError:
            print("Please enter a valid number.")

play_game()
