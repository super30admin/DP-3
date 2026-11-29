// Time Complexity: O(n + m), where n is the length of nums and m is the maximum element in nums.
// Space Complexity: O(m), for storing the sumArray.

// Approach: Create an array where each index stores the total points earned by picking all occurrences of that number.
// Since picking a number prevents us from picking its adjacent numbers, reduce the problem to the House Robber problem.
// Use two variables to keep track of the previous results and maximize the points by either picking or skipping the current number.

class Solution {
    public int deleteAndEarn(int[] nums) {
        int maxElement = Arrays.stream(nums).max().getAsInt();
        int[] sumArray = new int[maxElement+1];
        for(int i=0;i<nums.length;i++){
            sumArray[nums[i]] += nums[i];
        }
        int prev = sumArray[0];
        int curr = sumArray[1];
        for(int i=2;i<sumArray.length;i++){
            int temp = curr;
            curr = Math.max(curr,prev + sumArray[i]);
            prev = temp;
        }
        return curr;
        
    }
}
