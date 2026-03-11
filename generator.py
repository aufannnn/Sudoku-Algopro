import random
from copy import deepcopy
from board import is_valid

def fill_board(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                nums = list(range(1, 10))
                random.shuffle(nums)
                for num in nums:
                    if is_valid(board, row, col, num):
                        board[row][col] = num
                        if fill_board(board):
                            return True
                        board[row][col] = 0
                return False
    return True

def remove_numbers(board, difficulty=40):
    count = 0
    while count < difficulty:
        row, col = random.randint(0, 8), random.randint(0, 8)
        if board[row][col] != 0:
            board[row][col] = 0
            count += 1

def generate_puzzle():
    board = [[0 for _ in range(9)] for _ in range(9)]
    fill_board(board)
    puzzle = deepcopy(board)
    remove_numbers(puzzle, difficulty=45)
    return puzzle, board
