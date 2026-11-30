import heapq
import itertools
import time
from typing import Dict, List, Optional, Tuple

from helper import Board, SEARCH_LIMITS, SearchLimitError, StateTuple, UnsolvableBoardError, _build_result, _prepare, _raise_node_limit, _raise_timeout, _reconstruct_path, get_neighbors, heuristic

def solve_astar(initial_board: Board, size: Optional[int] = None) -> Dict[str, object]:
    """
    Menyelesaikan puzzle NxN menggunakan A* Search.
    Fungsi evaluasi f(n) = g(n) + h(n), dengan h(n) = Manhattan Distance + Linear Conflict.
    Priority queue: heapq dengan tuple (f_score, tie_breaker, g_score, state).
    Heuristik bersifat admissible sehingga solusi yang dihasilkan optimal
    (path cost sama dengan BFS). Closed list menggunakan set; sebuah state
    dikeluarkan kembali dari closed list jika ditemukan jalur yang lebih murah.
    """
    start_tuple, board_size, goal_tuple = _prepare(initial_board, size)
    limits = SEARCH_LIMITS["ASTAR"]
    max_nodes = int(limits["max_nodes"])
    timeout_sec = float(limits["timeout_sec"])

    start_time = time.perf_counter()

    if start_tuple == goal_tuple:
        return _build_result([list(start_tuple)], 0, start_time, board_size)

    # Counter sebagai tie-breaker agar heapq tidak membandingkan state
    counter = itertools.count()
    start_h = heuristic(start_tuple, board_size)
    heap: List[Tuple[int, int, int, StateTuple]] = [
        (start_h, next(counter), 0, start_tuple)  # (f, tie_breaker, g, state)
    ]
    best_g: Dict[StateTuple, int] = {start_tuple: 0}
    parent: Dict[StateTuple, Optional[StateTuple]] = {start_tuple: None}
    closed: set = set()
    expanded_nodes = 0

    while heap:
        _, _, g, current = heapq.heappop(heap)

        # Lewati entri usang (state ini sudah ditemukan lewat jalur lebih murah)
        if g > best_g[current] or current in closed:
            continue

        closed.add(current)
        expanded_nodes += 1  # dihitung setiap node di-pop untuk diekspansi

        if current == goal_tuple:
            steps = _reconstruct_path(parent, current)
            return _build_result(steps, expanded_nodes, start_time, board_size)

        if len(best_g) > max_nodes:
            _raise_node_limit("ASTAR", expanded_nodes, len(best_g), start_time)

        if (expanded_nodes & 1023) == 0 and (
            time.perf_counter() - start_time
        ) > timeout_sec:
            _raise_timeout("ASTAR", expanded_nodes, start_time)

        for next_state in get_neighbors(current, board_size):
            new_g = g + 1  # step cost selalu 1
            if next_state not in best_g or new_g < best_g[next_state]:
                best_g[next_state] = new_g
                parent[next_state] = current
                closed.discard(next_state)
                f_score = new_g + heuristic(next_state, board_size)
                heapq.heappush(
                    heap, (f_score, next(counter), new_g, next_state)
                )

    raise UnsolvableBoardError(
        "Konfigurasi papan tidak dapat diselesaikan (unsolvable)."
    )