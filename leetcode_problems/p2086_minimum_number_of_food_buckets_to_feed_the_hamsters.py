# You are given a 0-indexed string hamsters where hamsters[i] is either:
#  - 'H' indicating that there is a hamster at index i, or
#  - '.' indicating that index i is empty.
# You will add some number of food buckets at the empty indices
#  in order to feed the hamsters.
# A hamster can be fed if there is at least one food bucket to its left or to its right.
# More formally, a hamster at index i can be fed if you place a food bucket
#  at index i - 1 and/or at index i + 1.
# Return the minimum number of food buckets you should place at empty indices
#  to feed all the hamsters or -1 if it is impossible to feed all of them.
# --- --- --- ---
# 1 <= hamsters.length <= 10 ** 5
# hamsters[i] is either'H' or '.'.


def minimum_buckets(hamsters: str) -> int:
    # working_solution: (29.39%, 55.70%) -> (40ms, 20.25mb)  Time: O(n) Space: O(n)
    out: int = 0
    
    hamster_char: str = 'H'
    bucket_char: str = 'B'
    empty_char: str = '.'
    current: list[str] = list(hamsters)
    length: int = len(current)
    for index, char in enumerate(current):
        if hamster_char != char:
            continue
        fed: bool = False
        prev_index: int = index - 1
        next_index: int = index + 1
        if (0 <= prev_index < length
            and bucket_char == current[prev_index]):
            fed = True
        if (not fed and 0 <= next_index < length
            and empty_char == current[next_index]):
            out += 1
            current[next_index] = bucket_char
            fed = True
        if (not fed and 0 <= prev_index < length):
            if empty_char == current[prev_index]:
                out += 1
                current[prev_index] = bucket_char
                fed = True
            elif bucket_char == current[prev_index]:
                fed = True
        if not fed:
            return -1
    
    return out


# Time complexity: O(n)
# n - length of the input string `hamsters`
# --- --- --- ---
# Space complexity: O(n)


test: str = "H..H"
test_out: int = 2
assert test_out == minimum_buckets(test)

test = ".H.H."
test_out = 1
assert test_out == minimum_buckets(test)

test = ".HHH."
test_out = -1
assert test_out == minimum_buckets(test)
