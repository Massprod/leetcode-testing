# You are given a 0-indexed integer array nums of length n.
# The average difference of the index i is the absolute difference between
#  the average of the first i + 1 elements of nums and the average
#  of the last n - i - 1 elements.
# Both averages should be rounded down to the nearest integer.
# Return the index with the minimum average difference.
# If there are multiple such indices, return the smallest one.
# Note:
# - The absolute difference of two numbers is the absolute value of their difference.
# - The average of n elements is the sum of the n elements divided (integer division) by n.
# - The average of 0 elements is considered to be 0.
# --- --- --- ---
# 1 <= nums.length <= 10 ** 5
# 0 <= nums[i] <= 10 ** 5


def minimum_average_difference(nums: list[int]) -> int:
    # working_solution: (89.82%, 92.22%) -> (117ms, 29.29mb)  Time: O(n) Space: O(1)
    min_dif: int
    current: int

    n: int = len(nums)
    suffix: int = nums[0]
    prefix: int = 0
    for index in range(1, n):
        prefix += nums[index]
    suffix_size: int = 1
    prefix_size: int = n - 1
    if 0 != prefix_size:
        min_dif = abs(suffix // suffix_size - prefix // prefix_size)
    else:
        min_dif = abs(suffix // suffix_size)
    out: int = 0
    for index in range(1, n):
        suffix += nums[index]
        suffix_size += 1
        prefix -= nums[index]
        prefix_size -= 1
        if 0 != prefix_size:
            current = abs(suffix // suffix_size - prefix // prefix_size)
        else:
            current = abs(suffix // suffix_size)
        if min_dif > current:
            min_dif = current
            out = index
    
    return out


# Time complexity: O(n)
# n - length of the input array `nums`
# --- --- --- ---
# Space complexity: O(1)


test: list[int] = [2, 5, 3, 9, 5, 3]
test_out: int = 3
assert test_out == minimum_average_difference(test)

test = [0]
test_out = 0
assert test_out == minimum_average_difference(test)
