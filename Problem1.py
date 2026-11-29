# Time Complexity : O(max(n, max_element))
# Space Complexity : O(max_element)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Initiate a sumArr that will hold the sum of each number at the same numbered index.
#          2. Start iterating the sumArr from index 2 to avoid handling the IOB exceptions cleanly.
#          3. Each iteration checks the max between taking and skipping the current element and propogates further. By the end last index would hold the max sum possible.


class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        n = len(nums)
        
        sumArr = [0] * (max(nums) + 1)

        for num in nums:
            sumArr[num] += num
        
        for i in range(2, len(sumArr)):
            sumArr[i] = max(sumArr[i - 1], sumArr[i] + sumArr[i - 2])
        return sumArr[-1]


