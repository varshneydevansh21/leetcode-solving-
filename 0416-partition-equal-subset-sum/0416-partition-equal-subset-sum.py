class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        k = total // 2

        prev = [False] * (k + 1)
        prev[0] = True
        if nums[0] <= k:
            prev[nums[0]] = True

        for i in range(1, len(nums)):
            curr = [False] * (k + 1)
            curr[0] = True
            for target in range(1, k + 1):
                not_pick = prev[target]
                pick = prev[target - nums[i]] if nums[i] <= target else False
                curr[target] = pick or not_pick
            prev = curr

        return prev[k]