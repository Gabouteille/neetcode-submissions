class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map_index ={}
        for i in range(len(nums)):
            if target-nums[i] in map_index:
                return[min(i,map_index[target-nums[i]]),max(i,map_index[target-nums[i]])]
            else:
                map_index[nums[i]]=i
            
        

