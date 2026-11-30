# You are given an integer array nums.
# An integer in nums is a Mirror Exception if reversing its digits
#  (ignoring leading zeros) produces an integer that is not in nums.
# Return the value of the Mirror Exception, or -1 if none exists.
# It is guaranteed that at most one distinct value in nums is a Mirror Exception,
#  even if it appears multiple times.
# --- --- --- ---
# 1 <= nums.length <= 100
# 1 <= nums[i] <= 100
# It is guaranteed that at most one distinct value in nums is a Mirror Exception.


def find_mirror_exception(nums: list[int]) -> int:
    # working_solution: (62.50%, 50.00%) -> (7ms, 19.14mb)  Time: O(n * k) Space: O(n)
    used: set[int] = set(nums)
    prev: set[int] = set()

    for num in nums:
        if num in prev:
            continue
        reverse: int = int(str(num)[::-1])
        if reverse not in used:
            return num
        prev.add(num)

    return -1


# Time complexity: O(n * k)
# n - length of the input array `nums`
# k - average number of digits in `nums`
# --- --- --- ---
# Space complexity: O(n)


test: list[int] = [19, 18, 18, 18, 91]
test_out: int = 18
assert test_out == find_mirror_exception(test)

test = [7]
test_out = -1
assert test_out == find_mirror_exception(test)
