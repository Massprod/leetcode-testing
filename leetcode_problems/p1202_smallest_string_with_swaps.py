# You are given a string s, and an array of pairs of indices in the string pairs
#  where pairs[i] = [a, b] indicates 2 indices(0-indexed) of the string.
# You can swap the characters at any pair of indices in the given pairs any number of times.
# Return the lexicographically smallest string that s can be changed to after using the swaps.
# --- --- --- ---
# 1 <= s.length <= 10 ** 5
# 0 <= pairs.length <= 10 ** 5
# 0 <= pairs[i][0], pairs[i][1] < s.length
# s only contains lower case English letters.
from collections import defaultdict


def smallest_string_with_swaps(s: str, pairs: list[list[int]]) -> str:
    # working_solution: (5.05%, 8.39%) -> (4522ms, 59.6mb)  Time: O(n * (m * log m)) Space: O(n)
    # {node: [edges]}
    graph: dict[int, list[int]] = defaultdict(list)
    for node1, node2 in pairs: 
        graph[node1].append(node2)
        graph[node2].append(node1)

    def dfs(node: int, graph: dict[int, list[int]], visited: set[int]) -> str:
        current: list[int] = [node]
        visited.add(node)
        for edge in graph[node]:
            if edge in visited:
                continue
            current.extend(
                dfs(edge, graph, visited)
            )
        
        return current
    out: list[str] = [_ for _ in s]
    
    visited: set[int] = set()
    for node in graph.keys():
        if node in visited:
            continue
        cur: list[int] = dfs(node, graph, visited)
        cur_chars: list[str] = []
        sorted_cur: list[int] = sorted(cur)
        for index in sorted_cur:
            cur_chars.append(s[index])
        cur_chars.sort(reverse=True)
        for index in sorted_cur:
            out[index] = cur_chars.pop()

    return ''.join(out)


# Time complexity: O(n * (m * log m))
# n - number of nodes
# m - average slice size
# --- --- --- ---
# Space complexity: O(n)


test: str = "dcab"
test_pairs: list[list[str]] = [
    [0, 3], [1, 2]
]
test_out: str = "bacd"
assert test_out == smallest_string_with_swaps(test, test_pairs)

test = "dcab"
test_pairs = [
    [0, 3], [1, 2], [0, 2]
]
test_out = "abcd"
assert test_out == smallest_string_with_swaps(test, test_pairs)

test = "cba"
test_pairs = [
    [0, 1], [1, 2]
]
test_out = "abc"
assert test_out == smallest_string_with_swaps(test, test_pairs)
