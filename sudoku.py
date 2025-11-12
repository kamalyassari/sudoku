import random

def print_board(board):
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("-"*21)
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            print(board[i][j] if board[i][j] != 0 else ".", end=" ")
        print()

def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return i, j
    return None

def is_valid(board, num, pos):
    row, col = pos

    # Check row
    if num in board[row]:
        return False

    # Check column
    if num in [board[i][col] for i in range(9)]:
        return False

    # Check box
    start_row, start_col = 3*(row//3), 3*(col//3)
    for i in range(start_row, start_row+3):
        for j in range(start_col, start_col+3):
            if board[i][j] == num:
                return False
    return True

def solve(board):
    empty = find_empty(board)
    if not empty:
        return True  # Solved
    row, col = empty

    for num in range(1, 10):
        if is_valid(board, num, (row, col)):
            board[row][col] = num
            if solve(board):
                return True
            board[row][col] = 0
    return False

def generate_board():
    """Generates a partially filled valid Sudoku board"""
    board = [[0]*9 for _ in range(9)]
    # Fill some random cells
    for _ in range(15):
        row, col = random.randint(0,8), random.randint(0,8)
        num = random.randint(1,9)
        if is_valid(board, num, (row, col)):
            board[row][col] = num
    return board

if __name__ == "__main__":
    board = generate_board()
    print("Sudoku Puzzle:")
    print_board(board)

    if solve(board):
        print("\nSolved Sudoku:")
        print_board(board)
    else:
        print("No solution exists.")
