class Solution:
    def climbStairs(self, n: int) -> int:
        memo = []
        memo.append(1)
        memo.append(2)
        for i in range(2,n):
            memo.append(memo[i-2]+memo[i-1])
        return memo[n-1]
        