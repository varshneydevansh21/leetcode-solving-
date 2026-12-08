class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        left_sum = 0
        min_diff = float("inf")
        best_index = 0

        for i in range(n):
            left_sum += nums[i]
            right_sum = total_sum - left_sum

            left_count = i + 1
            right_count = n - i - 1

            left_avg = left_sum // left_count

            if right_count == 0:
                right_avg = 0
            else:
                right_avg = right_sum // right_count

            current_diff = abs(left_avg - right_avg)

            if current_diff < min_diff:
                min_diff = current_diff
                best_index = i

        return best_index