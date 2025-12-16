from sudoku import Sudoku
from tango  import Tango
from queens import Queens
from zip    import Zip

def main():
	print("""-- Guide --

Sudoku: 
- cells: 530070000 600195000 098000060 800060003 400803001 700020006 060000280 000419005 000080079

Tango: 
- cells: xxxx00 xxxx11 xxxxxx xxxxxx 01xxxx 00xxxx 
- equ: 11-12 12-22 55-56 55-65 56-66 65-66
- dif: 11-21 21-22

Queens: 
- cells: OOOPPPPP OBOPPPPP OOOOPPPP GGOGPPPP RGGGGWPP RRRRWWWW RRRDDWYW RRDDDWWW

Zip: 
- n: 6 
- cells: 11-1 31-2 32-2 32-3 33-4 43-5 53-6 54-7 55-8 65-9 61-10
- walls: 15-25 24-34 25-35 35-45 44-54 45-55 55-65
""")
	inp = input("name of game: ").lower()
	game = None

	if inp == "sudoku":
		game = Sudoku(input("cells: "))

	if inp == "tango":
		game = Tango(input("cells: "), {
			"=": input("equ: "),
			"*": input("dif: "),
		})

	if inp == "queens":
		game = Queens(input("cells: "))

	if inp == "zip":
		game = Zip(int(input("n: ")), input("cells: "), input("walls: "))

	if game:
		print("\n")
		game.print_board()

if __name__ == '__main__':
	main()
