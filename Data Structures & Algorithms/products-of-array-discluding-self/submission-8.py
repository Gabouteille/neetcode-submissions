class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        left_prod = deque([1])
        for i in range (n-1):
            left_prod.append(left_prod[i]*nums[i])
        
#valeur à geuche du i index (queue)

        right_prod = deque([1])
        for i in range (n-1):
            right_prod.append(right_prod[i]*nums[n-1-i])
#valeur à droite du i index (stack)

        output = []
        for i in range(n):
            val = left_prod.popleft() * right_prod.pop()
            output.append(val)
        return output
