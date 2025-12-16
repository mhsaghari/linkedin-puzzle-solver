# LinkedIn Games Puzzle Solver 🎮

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/mhsaghari/linkedin-puzzle-solver/commits/main)

A collection of Python scripts that automatically solve LinkedIn's interactive puzzle games. Perfect for developers who want to quickly complete LinkedIn's puzzle challenges or learn about puzzle-solving algorithms.

## 🧩 Supported Puzzles

| Puzzle | File | Description |
|--------|------|-------------|
| **Sudoku** | `sudoku.py` | Solves n×n Sudoku puzzles using backtracking algorithm |
| **Tango** | `tango.py` | Solves pattern matching puzzles |
| **Queens** | `queens.py` | Solves N-Queens variant puzzles on custom boards |
| **ZIP** | `zip.py` | Solves ZIP puzzle |

## 🚀 Quick Usage

```bash
# Clone the repository
git clone https://github.com/mhsaghari/linkedin-puzzle-solver.git
cd linkedin-puzzle-solver

# Run the interactive solver
python3 .

# or
python .
```

## 📋 Input Formats

### Sudoku Puzzle
```
cells: 530070000 600195000 098000060 800060003 400803001 700020006 060000280 000419005 000080079
```
0 is for empty cells.

### Tango Puzzle
```
cells: xxxx00 xxxx11 xxxxxx xxxxxx 01xxxx 00xxxx 
equ: 11-12 12-22 55-56 55-65 56-66 65-66
dif: 11-21 21-22
```
x is for empty cells.

### Queens Puzzle
```
cells: OOOPPPPP OBOPPPPP OOOOPPPP GGOGPPPP RGGGGWPP RRRRWWWW RRRDDWYW RRDDDWWW
```
Each letter is specific to a color range.

### ZIP Puzzle
```
n: 6 
cells: 11-1 31-2 32-2 32-3 33-4 43-5 53-6 54-7 55-8 65-9 61-10
walls: 15-25 24-34 25-35 35-45 44-54 45-55 55-65
```
cells: ij-number
walls: ij-ij

## 🛠️ Project Structure

```
linkedin-puzzle-solver/
├── __main__.py          # Main entry point with CLI interface
├── sudoku.py            # Sudoku puzzle solver
├── queens.py            # Queens puzzle solver  
├── tango.py             # Tango puzzle solver
├── zip.py               # ZIP puzzle solver
└── README.md            # The documentation
```

## 🔍 How It Works

All solvers use the backtracking algorithm. 
First, we check the available chances for each cell, and then we try to backtrack after filling in the single-chance cells.

## 🎯 Features

- ✅ **Simple interface** - Easy to use
- ✅ **Fast solving algorithms** - Optimized for LinkedIn puzzles
- ✅ **Multiple puzzle support** - Four different game types with no limit on the number of cells
- ✅ **No dependencies** - Pure Python, no external libraries required
- ✅ **Educational** - Learn puzzle-solving algorithms

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- LinkedIn for creating puzzle games
- Open source community

---

**💡 Pro Tip**: Use these solvers to understand the algorithms, then try solving the puzzles manually to improve your problem-solving skills!

---

Happy puzzle solving! 🎯
