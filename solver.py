import time
from board import is_valid

def solve(board, gui_update):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                for num in range(1, 10):
                    if is_valid(board, row, col, num):
                        board[row][col] = num
                        gui_update(row, col, num, 'guess')
                        time.sleep(0.005)
                        if solve(board, gui_update):
                            return True
                        board[row][col] = 0
                        gui_update(row, col, 0, 'guess')
                        time.sleep(0.005)
                return False
    return True

