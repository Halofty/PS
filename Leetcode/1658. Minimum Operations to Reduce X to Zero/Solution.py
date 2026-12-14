class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        target = sum(nums) - x
        if target < 0:
            return -1
        if target == 0:
            return len(nums)

        left = 0
        window_sum = 0
        longest = -1
        for right, value in enumerate(nums):
            window_sum += value
            # All values are positive, so shrinking only decreases the sum.
            while window_sum > target:
                window_sum -= nums[left]
                left += 1
            if window_sum == target:
                longest = max(longest, right - left + 1)

        return len(nums) - longest if longest != -1 else -1
