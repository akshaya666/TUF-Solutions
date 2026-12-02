class Solution:
    def subsetsWithDup(self, nums):

        nums.sort()
        #your code goes here
        result = []
        current = []
        
        def backtrack(index):

            
            result.append(current.copy())

            for i in range(index,len(nums)):

                if i > index and nums[i-1] == nums[i]:
                    continue
                
                current.append(nums[i])
                backtrack(i+1)
                current.pop()
            
        backtrack(0)
        return result 