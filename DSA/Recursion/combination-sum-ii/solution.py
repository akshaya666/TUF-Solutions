class Solution:
    def combinationSum2(self, nums, target):
        #your code goes here

        result, current = [],[]

        nums.sort()


        def backtrack(index,remaining):

            if remaining == 0:

                result.append(current.copy())
                return
            

            for i in range(index,len(nums)):

                if i>index and nums[i] == nums[i-1]:
                    continue 
                if nums[i] > remaining:
                    break
                
                current.append(nums[i])
                backtrack(i+1,remaining-nums[i])
                current.pop()
            
        backtrack(0,target)
            
        return result

