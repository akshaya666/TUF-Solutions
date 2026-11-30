class Solution:
    def longestConsecutive(self, nums):

        longest = 0

        num_set = set(nums)

        for num in num_set:

            if num-1 not in num_set:

                current_num = num

                count = 1
            
                while current_num+1 in num_set:

                    count+=1
                    current_num+=1
                
                longest = max(longest,count)
        return longest
