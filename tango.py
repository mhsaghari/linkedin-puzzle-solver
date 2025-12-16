class Tango:
	def __init__(self, text: str, constraints={}):
		self.text = text
		self.constraints = constraints
		self.rows = [[int(char) if char != "x" else None for char in row] for row in self.text.split()]
		self.cols = []
		self.equ = ()
		self.dif = ()
		self.valuate_cols()
		self.valuate_constraints()
		self.solve()

	def valuate_cols(self):
		self.cols = [[self.rows[i][j] for i in range(6)] for j in range(6)]

	def valuate_constraints(self):
		# convert "00-01" to ((0,0), (0,1))
		parse_constraint = lambda text: tuple(tuple(tuple(int(i) - 1 for i in pair) for pair in txt.split("-")) for txt in text.split())
		if "=" in self.constraints: self.equ = parse_constraint(self.constraints["="])
		if "*" in self.constraints: self.dif = parse_constraint(self.constraints["*"])

	def is_valid(self, i: int, j: int, val: int) -> bool:
		if sum(1 for x in self.rows[i] if x == val) >= 3: return False # check count in row
		if sum(1 for x in self.cols[j] if x == val) >= 3: return False # check count in col

		# check sequence in row
		for start in range(max(0, j - 2), min(4, j + 1)):
			if all(self.rows[i][start + k] == val for k in range(3) if self.rows[i][start + k] is not None):
				# if two are the same amount and we want the third, we put that
				if sum(1 for k in range(3) if self.rows[i][start + k] == val) >= 2:
					return False

		# check sequence in col
		for start in range(max(0, i-2), min(4, i+1)):
			if all(self.rows[start + k][j] == val for k in range(3) if self.rows[start + k][j] is not None):
				if sum(1 for k in range(3) if self.rows[start + k][j] == val) >= 2:
					return False

		# check constraints = (equ)
		for (cell1, cell2) in self.equ:
			if (i, j) == cell1:
				other_val = self.rows[cell2[0]][cell2[1]]
				if other_val is not None and other_val != val:
					return False
			elif (i, j) == cell2:
				other_val = self.rows[cell1[0]][cell1[1]]
				if other_val is not None and other_val != val:
					return False

		# check constraints * (dif)
		for (cell1, cell2) in self.dif:
			if (i, j) == cell1:
				other_val = self.rows[cell2[0]][cell2[1]]
				if other_val is not None and other_val == val:
					return False
					# log("dif ")
			elif (i, j) == cell2:
				other_val = self.rows[cell1[0]][cell1[1]]
				if other_val is not None and other_val == val:
					return False

		return True

	def find_empty(self):
		for i in range(6):
			for j in range(6):
				if self.rows[i][j] is None:
					return (i, j)
		return None

	def solve(self):
		if self.solve_with_logic():
			print("solved with logic")
			return True
		elif self.solve_with_backtracking():
			print("solved with backtracking")
			return True
		else:
			print("something is not correct")
			return False

	def solve_with_logic(self) -> bool:
		changed = True
		while changed:
			changed = False
			for i in range(6):
				for j in range(6):
					if self.rows[i][j] is None:
						possible = []
						for val in [0, 1]:
							if self.is_valid(i, j, val):
								possible.append(val)
						
						if len(possible) == 1:
							self.rows[i][j] = possible[0]
							self.valuate_cols()  # update cols
							changed = True
						elif len(possible) == 0:
							return False
		return self.is_complete()

	def solve_with_backtracking(self):
		empty = self.find_empty()
		if not empty:
			return True # solved
		
		i, j = empty

		for val in [0, 1]:
			if self.is_valid(i, j, val):
				self.rows[i][j] = val
				
				old_cols = [col[:] for col in self.cols]
				
				self.valuate_cols() # update sudoku
				
				if self.solve_with_backtracking():
					return True
				
				# backtrack if not respond
				self.rows[i][j] = None
				self.cols = old_cols
				
		return False

	def is_complete(self) -> bool:
		for i in range(6):
			for j in range(6):
				if self.rows[i][j] is None:
					return False
		return True

	def print_board(self):
		print("\n-- result --")
		for row in self.rows:
			print(" ".join(str(x) if x is not None else " " for x in row))


# tango = Tango("xxxx00 xxxx11 xxxxxx xxxxxx 01xxxx 00xxxx", {
# 	# "=": "00-01 01-11 44-45 44-54 45-55 54-55",
# 	# "*": "00-10 10-11",
# 	"=": "11-12 12-22 55-56 55-65 56-66 65-66",
# 	"*": "11-21 21-22",
# })
# tango.print_board()

# tango2 = Tango("0xxxxx x0xxxx xx0xxx xxx0xx xxxx0x xxxxx0", {
# 	"=": "13-14 15-25 16-26 31-41 36-46 51-61 63-64",
# 	"*": "52-62",
# })
# tango2.print_board()

# tango = Tango(input("enter cells: "), {
# 	"=": input("enter equ: "),
# 	"*": input("enter dif: "),
# })
# tango.print_board()
