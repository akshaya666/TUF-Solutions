class Solution:
    def subsetSums(self, nums):

        result = []

        current_sum = 0

        def backtrack(index,current_sum):

            if index == len(nums):
                result.append(current_sum)
                return

            backtrack(index+1,current_sum+nums[index])

            backtrack(index+1,current_sum)
        
        backtrack(0,0)
        return result

