WINS = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]


def winner(board):
    for a, b, c in WINS:
        if board[a] in "XO" and board[a] == board[b] == board[c]:
            return board[a]
    return None


def free(board):
    return [i for i in range(9) if board[i] not in "XO"]


def minimax(board, is_ai):
    """Score a position: +1 AI wins, -1 human wins, 0 draw."""
    won = winner(board)
    if won:
        return 1 if won == "O" else -1
    if not free(board):
        return 0
    scores = []
    for i in free(board):
        old = board[i]
        board[i] = "O" if is_ai else "X"
        scores.append(minimax(board, not is_ai))
        board[i] = old
    return max(scores) if is_ai else min(scores)


def best_move(board):
    def score(i):
        old = board[i]
        board[i] = "O"
        result = minimax(board, False)
        board[i] = old
        return result
    return max(free(board), key=score)


def show(board):
    for r in (0, 3, 6):
        print(" | ".join(board[r:r + 3]))


def main():
    board = list("123456789")
    print("You are X, AI is O. Type a number 1-9.")
    while True:
        show(board)
        choice = input("Your move: ").strip()
        if not choice.isdecimal() or int(choice) - 1 not in free(board):
            print("Invalid move, try again.")
            continue
        board[int(choice) - 1] = "X"
        if not winner(board) and free(board):
            board[best_move(board)] = "O"
        if winner(board) or not free(board):
            show(board)
            won = winner(board)
            print("You win!" if won == "X" else "AI wins!" if won == "O" else "It's a draw!")
            break


if __name__ == "__main__":
    main()
