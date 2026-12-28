class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        r = 0
        l = len(numbers)-1
        val = numbers[r]+numbers[l]
        while val!=target:
            if val > target:
                l-=1
            elif val < target:
                r+=1
            val = numbers[r]+numbers[l]
        return[r+1,l+1]

        