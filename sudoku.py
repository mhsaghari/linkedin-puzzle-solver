box_width  = { 4: 2, 6: 3, 8: 4, 9: 3, 12: 4, 16: 4 }
box_height = { 4: 2, 6: 2, 8: 2, 9: 3, 12: 3, 16: 4 }
box_count_in_row = { 4: 2, 6: 2, 8: 2, 9: 3, 12: 3, 16: 4 }

class Sudoku:
	def __init__(self, text: str):
		self.text = text
		self.rows = [[int(i) for i in row] for row in self.text.split()]
		self.cols = []
		self.boxs = []
		self.size = len(self.rows[0])
		self.w = box_width[self.size]
		self.h = box_height[self.size]
		self.valuate()
		self.solve()

	def box_index(self, i: int, j: int) -> int:
		return (i // self.h) * self.h + (j // self.w)

	def valuate(self):
		self.cols = [[row[i] for row in self.rows] for i in range(self.size)]
		self.set_boxs()

	def set_boxs(self):
		self.boxs = []
		for i in range(0, self.size, self.h):
			for j in range(0, self.size, self.w):
				box = []
				for h in range(self.h):
					box.extend(self.rows[i + h][j:j + self.w])
				self.boxs.append(box)

	def is_valid(self, i: int, j: int, num: int) -> bool:
		if num in self.rows[i]: return False # check row
		if num in self.cols[j]: return False # check col
		if num in self.boxs[self.box_index(i, j)]: return False # check box
		return True

	def find_empty(self):
		for i in range(self.size):
			for j in range(self.size):
				if self.rows[i][j] == 0:
					return (i, j)
		return None

	def solve(self):
		if self.solve_with_logic(): return True # first level
		return self.solve_with_backtracking() # use backtracking if not solve simple

	def solve_with_logic(self):
		changed = True
		while changed:
			changed = False
			for i in range(self.size):
				for j in range(self.size):
					if self.rows[i][j] == 0:
						possible = []
						for num in range(1, self.size + 1):
							if self.is_valid(i, j, num):
								possible.append(num)
						
						if len(possible) == 1:
							self.rows[i][j] = possible[0]
							self.valuate()  # update sudoki if possible numbers count is just one 
							changed = True
						elif len(possible) == 0:
							return False  # there is no way
		return self.is_complete()

	def solve_with_backtracking(self):
		empty = self.find_empty()
		if not empty:
			return True # solved
		
		i, j = empty
		
		for num in range(1, self.size + 1):
			if self.is_valid(i, j, num):
				self.rows[i][j] = num
				
				old_cols = [col[:] for col in self.cols]
				old_boxs = [box[:] for box in self.boxs]
				
				self.valuate() # update sudoku
				
				if self.solve_with_backtracking():
					return True
				
				# backtrack if not respond
				self.rows[i][j] = 0
				self.cols = old_cols
				self.boxs = old_boxs
				
		return False

	def is_complete(self):
		for i in range(self.size):
			for j in range(self.size):
				if self.rows[i][j] == 0:
					return False
		return True

	def print_board(self):
		print("\n-- result --")
		for row in self.rows:
			print(" ".join(map(str, row)))


# print("simple:")
# sudoku1 = Sudoku("530070000 600195000 098000060 800060003 400803001 700020006 060000280 000419005 000080079")
# sudoku1.print_board()

# print("\nmedium:")
# sudoku2 = Sudoku("000210 050000 030600 006040 000020 023000")
# sudoku2.print_board()

# print("\nempty:")
# sudoku3 = Sudoku("0000 0000 0000 0000")
# sudoku3.print_board()

# print("\nempty:")
# sudoku4 = Sudoku("00000000 00000000 00000000 00000000 00000000 00000000 00000000 00000000")
# sudoku4.print_board()

# sudoku5 = Sudoku(input("Enter cells: "))
# sudoku5.print_board()