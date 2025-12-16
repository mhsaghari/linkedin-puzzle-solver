class Queens:
	def __init__(self, text: str):
		self.text = text
		self.rows = [list(row) for row in text.split()]
		self.size = len(self.rows)
		
		# create color mapping
		self.color_map = {} # keys are cells (i, j) and values are color code
		self.color_groups = {} # keys are color codes and values are a list of the cells with this color [(i, j)...]
		for i in range(self.size):
			for j in range(self.size):
				color = self.rows[i][j]
				if color not in self.color_groups:
					self.color_groups[color] = []
				self.color_groups[color].append((i, j))
				self.color_map[(i, j)] = color
		
		self.solution = None

		if not self.solve():
			print("no solution exists")
	
	def is_valid(self, board: list, row: int, col: int) -> bool:
		# check row
		if '@' in board[row]:
			return False
		
		# check column
		for i in range(self.size):
			if board[i][col] == '@':
				return False
		
		# check color group
		color = self.color_map[(row, col)]
		for r, c in self.color_groups[color]:
			if board[r][c] == '@':
				return False
		
		# check diagonals (adjacent cells)
		directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
		for dr, dc in directions:
			r2, c2 = row + dr, col + dc
			if 0 <= r2 < self.size and 0 <= c2 < self.size:
				if board[r2][c2] == '@':
					return False
		
		return True
	
	def solve_backtracking(self, board: list, row: int = 0):
		if row == self.size:
			# check if all colors have exactly one queen
			color_count = {}
			for i in range(self.size):
				for j in range(self.size):
					if board[i][j] == '@':
						color = self.color_map[(i, j)]
						color_count[color] = color_count.get(color, 0) + 1
			
			# verify each color has exactly one queen
			for color in self.color_groups:
				if color_count.get(color, 0) != 1:
					return None
			
			return [row[:] for row in board]
		
		# try to place queen in this row
		for col in range(self.size):
			if self.is_valid(board, row, col):
				# place queen
				board[row][col] = '@' 
				
				# recurse
				result = self.solve_backtracking(board, row + 1)
				if result is not None:
					return result
				
				# backtrack
				board[row][col] = self.rows[row][col]
		
		return None
	
	def solve(self) -> bool:
		# create a working copy of the board
		board = [row[:] for row in self.rows]
		self.solution = self.solve_backtracking(board)
		return self.solution is not None
	
	def print_board(self):
		if self.solution is None:
			print("No solution found")
			return

		print("\n  | ", end="")
		for i in range(1, self.size + 1): print(i, end=" ")
		print("\n" + "-" * (self.size + 2) * 2)
		for i, row in enumerate(self.solution):
			# print(f"{i + 1} | " + " ".join(" " if x == None else str(x) for x in row))
			print(f"{i + 1} | " + " ".join("." if x != "@" else str(x) for x in row))

# input_str = "BBOOOPPP BBOOOOPG BOOOWWWG BBOOOWGG BBOYYYRG BBBBYRRG BBDDDRRR BBBDRRRR"
# input_str = "OOOPPPPP OBOPPPPP OOOOPPPP GGOGPPPP RGGGGWPP RRRRWWWW RRRDDWYW RRDDDWWW"
# queens = Queens(input_str)
