class Solution:
    def minSumOfLengths(self, arr: list[int], target: int) -> int:
        n = len(arr)
        left = [float("inf")] * n
        right = [float("inf")] * n

        # Calculate left array
        prefix_sum = 0
        sum_to_index = {0: -1}
        for i in range(n):
            prefix_sum += arr[i]
            if prefix_sum - target in sum_to_index:
                left[i] = i - sum_to_index[prefix_sum - target]
            if i > 0:
                left[i] = min(left[i], left[i - 1])
            sum_to_index[prefix_sum] = i

        # Calculate right array
        prefix_sum = 0
        sum_to_index = {0: n}
        for i in range(n - 1, -1, -1):
            prefix_sum += arr[i]
            if prefix_sum - target in sum_to_index:
                right[i] = sum_to_index[prefix_sum - target] - i
            if i < n - 1:
                right[i] = min(right[i], right[i + 1])
            sum_to_index[prefix_sum] = i

        # Find the minimum sum of lengths of two non-overlapping subarrays
        min_length = float("inf")
        for i in range(n - 1):
            if left[i] < float("inf") and right[i + 1] < float("inf"):
                min_length = min(min_length, left[i] + right[i + 1])

        return min_length if min_length < float("inf") else -1