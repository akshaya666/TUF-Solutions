class Solution:
    def majorityElementTwo(self, nums):

        candidate_1,candidate_2 = None,None

        count_1,count_2 = 0,0 

        result = []

        n = len(nums)

        for num in nums:

            if num == candidate_1:
                count_1+=1
            elif num == candidate_2:
                count_2+=1
            elif count_1 == 0:
                candidate_1 = num
                count_1 = 1
            elif count_2 == 0:
                candidate_2 = num
                count_2 = 1
            else:
                count_1-=1
                count_2-=1
            
        count_1,count_2 = 0,0

        for num in nums:

            if num == candidate_1:
                count_1+=1
            elif num == candidate_2:
                count_2 +=1
        
        if count_1 > n//3:

            result.append(candidate_1)
        if count_2 > n//3:

            result.append(candidate_2)
        
        return result

