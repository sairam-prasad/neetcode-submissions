class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
    
        if len(nums)==0:
            return 0 
        nums.sort()
        longest = 1
        for i in range(len(nums)):
        
            if i>0 and nums[i]== nums[i-1]:
                continue 

            elif nums[i]== nums[i-1]+1:
                count +=1 

            else:
                count = 1 

            longest = max(longest, count)

        return longest