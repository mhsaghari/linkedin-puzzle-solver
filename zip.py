class Zip:
	def __init__(self, n, numbered_cells: str, walls: str):
		"""
		Initialize the solver.
		:param n: size of the grid (n x n)
		:param numbered_cells: dict where keys are cell coordinates (r, c) and values are the numbers assigned to them.
		"""
		numbered_cells = dict([tuple(int(y) if i == 1 else tuple(int(j) - 1 for j in y) for i, y in enumerate(x.split("-"))) for x in numbered_cells.split()])
		walls = tuple(tuple(tuple(int(i) - 1 for i in pair) for pair in txt.split("-")) for txt in walls.split())

		self.n = n
		self.N = n * n
		self.numbered_cells = numbered_cells
		self.numbers = sorted(set(numbered_cells.values()))
		self.min_number = self.numbers[0]
		self.max_number = self.numbers[-1]
		self.start_cell = None
		self.end_cell = None
		for cell, num in self.numbered_cells.items():
			if num == self.min_number:
				self.start_cell = cell
			if num == self.max_number:
				self.end_cell = cell
		if self.start_cell is None or self.end_cell is None:
			raise ValueError("Missing start or end cell")
		self.walls = set()
		self.walls = {frozenset({cell1, cell2}) for cell1, cell2 in walls}

	def is_adjacent_without_wall(self, cell1, cell2):
		"""
		Check if two cells are adjacent and without a wall between them.
		"""
		r1, c1 = cell1
		r2, c2 = cell2
		if abs(r1 - r2) + abs(c1 - c2) != 1:
			return False
		return frozenset({cell1, cell2}) not in self.walls

	def get_neighbors(self, cell):
		"""
		Get all adjacent cells without walls from the given cell.
		"""
		r, c = cell
		neighbors = []
		for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
			r2 = r + dr
			c2 = c + dc
			if 0 <= r2 < self.n and 0 <= c2 < self.n:
				if self.is_adjacent_without_wall(cell, (r2, c2)):
					neighbors.append((r2, c2))
		return neighbors

	def solve(self):
		"""
		Solve the puzzle and return the path as a list of cells.
		"""
		path = [self.start_cell]
		used = set(path)
		next_number = self.min_number + 1  # The next number to be added in the sequence

		return self.backtrack(path, used, next_number)

	def backtrack(self, path, used, next_number):
		if len(path) == self.N:
			# All cells are visited; check if all numbers have been added in order
			if next_number > self.max_number:
				return path
			else:
				return None

		current_cell = path[-1]
		neighbors = self.get_neighbors(current_cell)
		for neighbor in neighbors:
			if neighbor in used:
				continue
			if neighbor in self.numbered_cells:
				num = self.numbered_cells[neighbor]
				if num != next_number:
					continue  # Can only add if it is the next number in the sequence
			# Add the neighbor to the path
			path.append(neighbor)
			used.add(neighbor)
			new_next_number = next_number
			if neighbor in self.numbered_cells:
				new_next_number += 1
			result = self.backtrack(path, used, new_next_number)
			if result is not None:
				return result
			# Backtrack
			path.pop()
			used.remove(neighbor)
		return None

	def print_board(self):
		def double(x) -> str:
			x = str(x)
			return x + " " if len(x) < 2 else x
		
		path = self.solve()

		empty_board = [[None for i in range(self.n)] for i in range(self.n)]
		for cell, num in self.numbered_cells.items():
			i, j = cell
			empty_board[i][j] = num

		for row in empty_board:
			print(" ".join(double(x) if x != None else ". " for x in row))

		if path:
			print("\nsolved:\n")

			board = [[None for i in range(self.n)] for i in range(self.n)]
			for i, cell in enumerate(path):
				board[cell[0]][cell[1]] = i + 1

			for row in board:
				print(" ".join(double(x) for x in row))
		else:
			print("no path found.")


# zip_puzzle = Zip(6,
# 	"11-1 31-2 32-2 32-3 33-4 43-5 53-6 54-7 55-8 65-9 61-10", 
# 	"15-25 24-34 25-35 35-45 44-54 45-55 55-65"
# )
# zip_puzzle.print_board()
