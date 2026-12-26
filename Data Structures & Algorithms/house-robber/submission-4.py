class Solution:
    def rob(self, nums: List[int]) -> int:
        
        if len(nums)<3:
            return max(nums)

        memo =[nums[0],nums[1],nums[0]+nums[2]]

        for i in range(3,len(nums)):
            memo.append(max(memo[i-3]+nums[i],memo[i-2]+nums[i]))
        return max(memo[len(nums)-1],memo[len(nums)-2])
