class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        l, r = 0, k
        curr_sum = sum(nums[:k])
        max_sum = curr_sum

        while r < len(nums):
            curr_sum += nums[r] - nums[l]
            max_sum = max(max_sum, curr_sum)
            l += 1
            r += 1

        return max_sum / k