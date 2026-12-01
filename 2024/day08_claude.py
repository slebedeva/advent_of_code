# created by Claude 3.5
from typing import Set, Dict, List, Tuple
import numpy as np
from numpy.typing import NDArray

def parse_input(filename: str) -> NDArray:
    """Parse input file into numpy array."""
    with open(filename) as f:
        inp = f.read().splitlines()
    return np.array([[n for n in row] for row in inp])

def find_antennas(grid: NDArray) -> Dict[str, List[Tuple[int, int]]]:
    """Find coordinates of all antennas by type."""
    keys = np.unique(grid).tolist()
    antennas = {k: [] for k in keys}
    
    for row in range(grid.shape[0]):
        for col in range(grid.shape[1]):
            char = grid[row][col]
            if char != ".":
                antennas[char].append((row, col))
    return antennas

def calculate_antinodes(grid: NDArray, antennas: Dict[str, List[Tuple[int, int]]]) -> Set[Tuple[int, int]]:
    """Calculate valid antinode positions."""
    antinodes = set()
    
    for antenna_type, positions in antennas.items():
        if len(positions) <= 1:
            continue
            
        for i, curr_pos in enumerate(positions[1:], 1):
            row, col = curr_pos
            for prev_pos in positions[:i]:
                row_diff = row - prev_pos[0]
                col_diff = col - prev_pos[1]
                
                antinodes.add((prev_pos[0] - row_diff, prev_pos[1] - col_diff))  # above/left
                antinodes.add((row + row_diff, col + col_diff))  # below/right)
    
    return {(i,j) for i,j in antinodes 
            if 0 <= i < grid.shape[0] and 0 <= j < grid.shape[1]}

def solve(filename: str) -> int:
    """Main solution function."""
    grid = parse_input(filename)
    antennas = find_antennas(grid)
    antinodes = calculate_antinodes(grid, antennas)
    return len(antinodes)

if __name__ == "__main__":
    print(solve("input.txt"))
