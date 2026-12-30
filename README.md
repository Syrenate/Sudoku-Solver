# Sudoku Solver
This is my implementation of a Sudoku puzzle solver, with preset puzzles and custom puzzle solving. Relies on pruning possible board states, and branching when pruning becomes redundant.

<p align="center">
  <img src="res/solver-gui-v1.png" alt="V1 of the GUI implementation for the solver"/>
</p>

## Instructions
If you have [uv](https://astral.sh) installed, the project may be run directly from GitHub via the following: 
```bash
uvx --from git+[https://github.com](https://github.com/Syrenate/Sudoku-Solver) sudoku-solver
```

Alternatively, to build from source, clone the repository and initialize a python virtual environment and run from there.
```bash
git clone https://github.com/Syrenate/Sudoku-Solver
cd Sudoku-Solver
python3 -m venv .venv
source .venv/bin/activate
pip install .
```
The program may then be run by running ```sudoku-solver```.


## To-do
- Optimize & expand solution finding (recognise and disregard redundant branches, and explore & return more solutions if possible)
- A lot of GUI tweaks.
