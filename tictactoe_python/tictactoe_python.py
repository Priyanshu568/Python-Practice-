board = [str(i) for i in range(1, 10)]


def display_board(board):
  for i in range(0, 9, 3):
    print(f"{board[i]}, {board[i+1]}, {board[i+2]}")


current_player = "X"


def check_winner(board):
  winning_lines = [
      (0, 1, 2),
      (3, 4, 5),
      (6, 7, 8),
      (0, 3, 6),
      (1, 4, 7),
      (2, 5, 8),
      (0, 4, 8),
      (2, 4, 6),
  ]
  for a, b, c in winning_lines:
    if board[a] == board[b] == board[c]:
      return board[a]
  return None  # Moved outside the loop


while True:
  display_board(board)
  choice = input(f"Player {current_player}, choose a position (1-9): ")
  board[int(choice) - 1] = current_player

  winner = check_winner(board)
  if winner:
    display_board(board)
    print(f"Player {winner} wins!")
    break

  if current_player == "X":
    current_player = "O"
  else:
    current_player = "X"