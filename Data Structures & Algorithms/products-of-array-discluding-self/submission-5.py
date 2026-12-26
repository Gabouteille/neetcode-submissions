class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        count = 0
        for i in nums:
        
            if i !=0:
                prod *= i
            
            else:
                count +=1
                if count == 2:
                    return [0]*len(nums)

        if count == 1:
            output = [0]*len(nums)
            output[nums.index(0)] = prod
            return output

        else :
            output = [prod//x for x in nums]
            return output
            

