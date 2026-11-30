"""
You are given an integer array nums. You want to maximize the number of points you get by performing the following operation any number of times:

Pick any nums[i] and delete it to earn nums[i] points. Afterwards, you must delete every element equal to nums[i] - 1 and every element equal to nums[i] + 1.
Return the maximum number of points you can earn by applying the above operation some number of times.
"""

# Time complexity : O(n)
# Space complexity : O(n)

class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        max_val = max(nums)
        freq = [0] * (max_val + 1)
        for i in nums:
            freq[i] += i
        dp = [0] * len(freq)
        dp[0] = freq[0]
        dp[1] = max(dp[0], freq[1])
        for i in range(2, len(freq)):
            dp[i] = max(dp[i-1], freq[i] + dp[i-2])
        return dp[max_val]

# Optimizing space: O(1) using variables since we only want the curr and prev values. we need not need an array for that.

class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        max_val = max(nums)
        freq = [0] * (max_val + 1)
        for i in nums:
            freq[i] += i
        prev = freq[0]
        curr = max(prev, freq[1])
        for i in range(2, len(freq)):
            temp = curr
            curr = max(curr, freq[i] + prev)
            prev = temp
        return curr
