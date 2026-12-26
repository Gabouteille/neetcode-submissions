class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        listi = [0]*2000
        for inte in nums:
             listi[inte+1000]+=1
        
        output=[]
        for i in range(k):
            max_val = max(listi)
            output.append(listi.index(max_val)-1000)
            listi[listi.index(max_val)]=0
        return output

        
