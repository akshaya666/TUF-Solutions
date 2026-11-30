class Solution:
    def subarraySum(self, nums, k):

        prefix_sum = 0

        prefix_mp = {0:1}

        count = 0

        for i in range(0,len(nums)):

            prefix_sum += nums[i]

            reqd = prefix_sum - k 

            if reqd in prefix_mp:

                count +=prefix_mp[reqd]
            
            prefix_mp[prefix_sum] = prefix_mp.get(prefix_sum,0)+1
        
        return count

      
