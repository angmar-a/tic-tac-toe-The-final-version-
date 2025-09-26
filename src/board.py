# board.py
class Board:
    def __init__(self):
        self.size = 3
        self.grid = [[" " for _ in range(self.size)] for _ in range(self.size)]

    def render(self):
        lines = []
        for i, row in enumerate(self.grid):
            lines.append(" | ".join(row))
            if i < self.size - 1:
                lines.append("-" * 9)
        return "\n".join(lines)
    def copy(self):
        new_board = Board()
        new_board.grid = [row[:] for row in self.grid]
        return new_board
    def index_to_coords(self, index):
        """Convert 0–8 flat index to (row, col)."""
        if index < 0 or index >= 9:
            raise ValueError("Index must be between 0 and 8.")
        row = index // 3
        col = index % 3
        return row, col

    def empty_at(self, index):
        row, col = self.index_to_coords(index)
        return self.grid[row][col] == " "

    def place(self, index, mark):
        row, col = self.index_to_coords(index)
        if self.grid[row][col] != " ":
            raise ValueError("That cell is already taken.")
        self.grid[row][col] = mark

    def winner(self):
        lines = []

        # Rows and columns
        for i in range(self.size):
            lines.append(self.grid[i])  # Row
            lines.append([self.grid[j][i] for j in range(self.size)])  # Column

        # Diagonals
        lines.append([self.grid[i][i] for i in range(self.size)])
        lines.append([self.grid[i][self.size - 1 - i] for i in range(self.size)])

        for line in lines:
            if line.count(line[0]) == self.size and line[0] != " ":
                return line[0]

        return None

    def is_full(self):
        return all(cell != " " for row in self.grid for cell in row)
