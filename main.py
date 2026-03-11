import tkinter as tk
from solver import solve
from generator import generate_puzzle

CELL_SIZE = 50

class SudokuGUI:
    def __init__(self, puzzle, preset_mask):
        self.root = tk.Tk()
        self.root.title("Sudoku Solver")
        self.canvas = tk.Canvas(self.root, width=450, height=450)
        self.canvas.pack()
        self.board = puzzle
        self.preset_mask = preset_mask
        self.cells = [[None for _ in range(9)] for _ in range(9)]

        self.draw_grid()
        self.draw_numbers()
        self.root.after(500, self.start_solving)
        self.root.mainloop()

    def draw_grid(self):
        for i in range(10):
            width = 3 if i % 3 == 0 else 1
            self.canvas.create_line(0, i * CELL_SIZE, 450, i * CELL_SIZE, width=width)
            self.canvas.create_line(i * CELL_SIZE, 0, i * CELL_SIZE, 450, width=width)

    def draw_numbers(self):
        for i in range(9):
            for j in range(9):
                x = j * CELL_SIZE + 25
                y = i * CELL_SIZE + 25
                num = self.board[i][j]
                if num != 0:
                    tag = f"{i}_{j}"
                    font = ("Arial", 18, "bold") if self.preset_mask[i][j] else ("Arial", 18)
                    fill = "black" if self.preset_mask[i][j] else "blue"
                    self.cells[i][j] = self.canvas.create_text(x, y, text=str(num), font=font, fill=fill, tags=tag)#type:ignore

    def gui_update(self, row, col, num, mode):
        self.board[row][col] = num
        tag = f"{row}_{col}"
        self.canvas.delete(tag)
        if num != 0:
            x = col * CELL_SIZE + 25
            y = row * CELL_SIZE + 25
            fill = "black" if self.preset_mask[row][col] else "blue"
            font = ("Arial", 18, "bold") if self.preset_mask[row][col] else ("Arial", 18)
            self.cells[row][col] = self.canvas.create_text(x, y, text=str(num), font=font, fill=fill, tags=tag)
        self.root.update()

    def start_solving(self):
        solve(self.board, self.gui_update)


if __name__ == "__main__":
    puzzle, solution = generate_puzzle()
    preset_mask = [[cell != 0 for cell in row] for row in puzzle]
    SudokuGUI(puzzle, preset_mask)
