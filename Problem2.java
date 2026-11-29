// Time Complexity: O(n * m), where n is the number of rows and m is the number of columns.
// Space Complexity: O(n * m), as a 2D DP array is used.

// Approach: Create a 2D DP array where dp[i][j] represents the minimum falling path sum to reach cell (i, j), and initialize the first row with the values of the matrix.
// For each remaining cell, add its value to the minimum of the valid cells directly above, diagonally left and diagonally right in the previous row.
// Return the minimum value from the last row of the DP array.

// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this : No
class Solution {
    public int minFallingPathSum(int[][] matrix) {
        int[][] dp = new int[matrix.length][matrix[0].length];
        for(int i=0;i<matrix.length;i++){
            dp[0][i] = matrix[0][i];
        }
        for(int i=1;i<matrix.length;i++){
            for(int j=0;j<matrix[0].length;j++){
                dp[i][j] = dp[i-1][j];
                if(j>0){
                    dp[i][j] = Math.min(dp[i][j],dp[i-1][j-1]);
                }
                if(j<matrix[0].length-1){
                    dp[i][j] = Math.min(dp[i][j],dp[i-1][j+1]);
                }
                dp[i][j] = dp[i][j] + matrix[i][j];
            }
        }
        int sum = Integer.MAX_VALUE;
        for(int i=0;i<matrix[0].length;i++){
            sum = Math.min(sum,dp[matrix.length-1][i]);
        }
        return sum;
    }
}
