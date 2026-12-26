class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)<4:
            return max(nums)

        memo =[nums[0+1],nums[1+1],nums[0+1]+nums[2+1]]
        memo1 = [nums[0],nums[1],nums[0]+nums[2]]

        for i in range(3,len(nums)-1):
            memo.append(max(memo[i-3],memo[i-2])+nums[i+1])
            memo1.append(max(memo1[i-3],memo1[i-2])+nums[i])
        return max(memo[len(memo)-1],memo[len(memo)-2],memo1[len(memo)-2],memo1[len(memo)-1])
