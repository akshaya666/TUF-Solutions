class Solution:
    def checkSubsequenceSum(self, nums, k):
        #your code goes here

        def solve(index,current_sum):

            if current_sum == k:
                return True
            
            if index == len(nums):
                return False
            
            if current_sum > k:
                return False
            
            if solve(index+1,current_sum+nums[index]):
                return True

            if solve(index+1,current_sum):
                return True
            
            return False
        return solve(0,0)