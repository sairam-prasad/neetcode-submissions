class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        left = 1 
        result = [1]* len(nums)
        for i in range(len(nums)):
            result[i] = result[i]* left 
            left = left* nums[i]

        right = 1 

        for i in range(len(nums)-1, -1, -1):
            result[i]= result[i]* right
            right = right* nums[i]

        return result
            