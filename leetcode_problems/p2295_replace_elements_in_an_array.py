# You are given a 0-indexed array nums that consists of n distinct positive integers.
# Apply m operations to this array, where in the ith operation
#  you replace the number operations[i][0] with operations[i][1].
# It is guaranteed that in the ith operation:
#  - operations[i][0] exists in nums.
#  - operations[i][1] does not exist in nums.
# Return the array obtained after applying all the operations.
# --- --- --- ---
# n == nums.length
# m == operations.length
# 1 <= n, m <= 10 ** 5
# All the values of nums are distinct.
# operations[i].length == 2
# 1 <= nums[i], operations[i][0], operations[i][1] <= 10 ** 6
# operations[i][0] will exist in nums when applying the ith operation.
# operations[i][1] will not exist in nums when applying the ith operation.


def array_change(nums: list[int], operations: list[list[int]]) -> list[int]:
    # working_solution: (15.07%, 69.41%) -> (93ms, 67.5mb)  Time: O(n + m) Space: O(n)
    fast_nums: dict[int, int] = {
        value: index for index, value in enumerate(nums)
    }

    for first, second in operations:
        t_index: int = fast_nums[first]
        nums[t_index] = second
        fast_nums.pop(first)
        fast_nums[second] = t_index

    return nums


# Time complexity: O(n + m)
# n - length of the input array `nums`
# m - length of the input array `operations`
# --- --- --- ---
# Space complexity: O(n)


test: list[int] = [1, 2, 4, 6]
test_operations: list[list[int]] = [
    [1, 3], [4, 7], [6, 1]
]
test_out: list[int] = [3, 2, 7, 1]
assert test_out == array_change(test, test_operations)

test = [1, 2]
test_operations = [
    [1, 3], [2, 1], [3, 2]
]
test_out = [2, 1]
assert test_out == array_change(test, test_operations)
