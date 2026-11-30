from collections import deque
import time
from typing import Dict, Optional

from helper import Board, SEARCH_LIMITS, SearchLimitError, StateTuple, UnsolvableBoardError, _build_result, _prepare, _raise_node_limit, _raise_timeout, _reconstruct_path, get_neighbors

def solve_bfs(initial_board: Board, size: Optional[int] = None) -> Dict[str, object]:
    """
    Menyelesaikan puzzle NxN menggunakan Breadth-First Search (BFS).
    Dilengkapi batas jumlah state tersimpan dan timeout agar server aman.
    Mengembalikan dictionary sesuai kontrak REST API:
    {
        "steps": [...],
        "size": int,
        "metrics": {
            "expandedNodes": int,
            "executionTimeMs": float,
            "pathCost": int
        }
    }
    """
    start_tuple, board_size, goal_tuple = _prepare(initial_board, size)
    limits = SEARCH_LIMITS["BFS"]
    max_nodes = int(limits["max_nodes"])
    timeout_sec = float(limits["timeout_sec"])

    start_time = time.perf_counter()

    if start_tuple == goal_tuple:
        return _build_result([list(start_tuple)], 0, start_time, board_size)

    queue: deque = deque([start_tuple])
    visited: set = {start_tuple}
    parent: Dict[StateTuple, Optional[StateTuple]] = {start_tuple: None}
    expanded_nodes = 0

    while queue:
        current = queue.popleft()
        expanded_nodes += 1

        if current == goal_tuple:
            steps = _reconstruct_path(parent, current)
            return _build_result(steps, expanded_nodes, start_time, board_size)

        if len(visited) > max_nodes:
            _raise_node_limit("BFS", expanded_nodes, len(visited), start_time)

        if (expanded_nodes & 1023) == 0 and (
            time.perf_counter() - start_time
        ) > timeout_sec:
            _raise_timeout("BFS", expanded_nodes, start_time)

        for next_state in get_neighbors(current, board_size):
            if next_state not in visited:
                visited.add(next_state)
                parent[next_state] = current
                queue.append(next_state)

    raise UnsolvableBoardError(
        "Konfigurasi papan tidak dapat diselesaikan (unsolvable)."
    )