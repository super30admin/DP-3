#Problem 1
#Using Dynamic programming. This is a variation of House robber problem.
#T: O(n+max(n))
#S: O(max(n))


class Solution:
class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        maxVal = 0

        for num in nums:
            maxVal = max(maxVal, num)

        arr = [0] * (maxVal+1)
        for num in nums:
            arr[num] += num

        dp = [0] * (maxVal+1)
        dp[0] = 0
        dp[1] = max(dp[0], arr[1])

        for i in range(2, (maxVal+1)):
            dp[i] = max(dp[i-1], dp[i-2] + arr[i])

        return dp[maxVal]