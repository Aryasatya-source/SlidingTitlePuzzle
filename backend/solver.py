from typing import Dict, Optional
from bfs import solve_bfs
from gbfs import solve_gbfs
from astar import solve_astar
from helper import Board

# ==============================================================================
# DISPATCHER UTAMA (PINTU MASUK UNTUK REST API app.py)
# ==============================================================================
def solve_puzzle(
    algorithm: str, board: Board, size: Optional[int] = None
) -> Dict[str, object]:
    """Menghubungkan request dari app.py ke fungsi solver yang dipilih."""
    if not isinstance(algorithm, str):
        raise ValueError("Algoritma harus berupa string.")

    algo = algorithm.upper()
    if algo == "BFS":
        return solve_bfs(board, size)
    elif algo == "GBFS":
        return solve_gbfs(board, size)
    elif algo == "ASTAR":
        return solve_astar(board, size)
    raise ValueError(f"Algoritma '{algorithm}' tidak dikenal.")