import heapq
import itertools
import time
from typing import Dict, List, Optional, Tuple

from helper import Board, SEARCH_LIMITS, SearchLimitError, StateTuple, UnsolvableBoardError, _build_result, _prepare, _raise_node_limit, _raise_timeout, _reconstruct_path, get_neighbors, heuristic

def solve_gbfs(initial_board: Board, size: Optional[int] = None) -> Dict[str, object]:
    """
    Menyelesaikan puzzle NxN menggunakan Greedy Best-First Search (GBFS).
    Fungsi evaluasi f(n) = h(n), dengan h(n) = Manhattan Distance + Linear Conflict.
    Priority queue: heapq dengan tuple (h_score, tie_breaker, state).
    """
    start_tuple, board_size, goal_tuple = _prepare(initial_board, size)
    limits = SEARCH_LIMITS["GBFS"]
    max_nodes = int(limits["max_nodes"])
    timeout_sec = float(limits["timeout_sec"])

    start_time = time.perf_counter()

    if start_tuple == goal_tuple:
        return _build_result([list(start_tuple)], 0, start_time, board_size)

    # Counter sebagai tie-breaker agar heapq tidak membandingkan state
    counter = itertools.count()
    heap: List[Tuple[int, int, StateTuple]] = [
        (heuristic(start_tuple, board_size), next(counter), start_tuple)
    ]
    visited: set = {start_tuple}
    parent: Dict[StateTuple, Optional[StateTuple]] = {start_tuple: None}
    expanded_nodes = 0

    while heap:
        _, _, current = heapq.heappop(heap)
        expanded_nodes += 1  # dihitung setiap node di-pop (sama seperti BFS)

        if current == goal_tuple:
            steps = _reconstruct_path(parent, current)
            return _build_result(steps, expanded_nodes, start_time, board_size)

        if len(visited) > max_nodes:
            _raise_node_limit("GBFS", expanded_nodes, len(visited), start_time)

        if (expanded_nodes & 1023) == 0 and (
            time.perf_counter() - start_time
        ) > timeout_sec:
            _raise_timeout("GBFS", expanded_nodes, start_time)

        for next_state in get_neighbors(current, board_size):
            if next_state not in visited:
                visited.add(next_state)
                parent[next_state] = current
                heapq.heappush(
                    heap,
                    (heuristic(next_state, board_size), next(counter), next_state),
                )

    raise UnsolvableBoardError(
        "Konfigurasi papan tidak dapat diselesaikan (unsolvable)."
    )