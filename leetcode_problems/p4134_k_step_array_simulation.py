# You are given an integer array nums of length n and an integer k.
# Initially, updated is a copy of nums.
# In each step, updated is modified using nums.
# For each index i, independently apply the following rules:
#  - If i > 0 and nums[i] > nums[i - 1], increment updated[i] by 1.
#  - If i < n - 1 and nums[i] <= nums[i + 1], decrement updated[i] by 1.
# All updates are performed simultaneously, using only the values from the current
#  array nums to determine the changes.
# After computing the updated array for the current step,
#  set nums = updated for the next step.
# Return nums after exactly k steps.
# --- --- --- ---
# 2 <= n == nums.length <= 100
# 1 <= nums[i] <= 100
# 1 <= k <= 100


def simulate_array(nums: list[int], k: int) -> list[int]:
    # working_solution: (50%, 100%) -> (143ms, 19.03mb)  Time: O(n * k) Space: O(n)
    n: int = len(nums)
    for _ in range(k):
        updated: list[int] = nums[:]
        for index in range(n):
            if index > 0 and nums[index] > nums[index - 1]:
                updated[index] += 1
            if index < n - 1 and nums[index] <= nums[index + 1]:
                updated[index] += -1
        # We can alter it
        nums = updated
    
    return nums


# Time complexity: O(n * k)
# n - length of the input array `nums`
# --- --- --- ---
# Space complexity: O(n)


test: list[int] = [3, 1, 2, 4, 2]
test_k: int = 1
test_out: list[int] = [3, 0, 2, 5, 2]
assert test_out == simulate_array(test, test_k)

test = [1, 1, 2, 2]
test_k = 2
test_out = [-1, -1, 2, 2]
assert test_out == simulate_array(test, test_k)
