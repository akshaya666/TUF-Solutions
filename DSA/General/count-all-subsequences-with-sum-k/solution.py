class Solution:
    def countSubsequenceWithTargetSum(self, nums, k):
        #your code goes here

        count = 0

        def solve(index,current_sum):

            if len(nums) == index:

                return 1 if current_sum == k else 0 
            
            return solve(index+1,current_sum+nums[index]) + solve(index+1,current_sum)
        
        return solve(0,0)

            

