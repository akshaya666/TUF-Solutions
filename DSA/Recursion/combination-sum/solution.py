class Solution:
    def combinationSum(self, nums, target):

        nums.sort()

        result = []
        
        current = []

        def backtrack(index,remaining):

            if remaining == 0:

                result.append(current.copy())

            for i in range(index,len(nums)):

                if nums[i]> remaining:
                    break

                current.append(nums[i])

                backtrack(i,remaining-nums[i])

                current.pop()

        backtrack(0,target)
        return result      
