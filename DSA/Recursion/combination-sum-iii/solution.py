class Solution:
    def combinationSum3(self, k, n):
        #your code goes here

        result = []
        current = []

        def backtrack(index,remaining):

            if len(current) == k:

                if remaining == 0:

                    result.append(current.copy())
            if remaining <=0:
                return 
            
            for i in range(index,10):

                current.append(i)

                backtrack(i+1,remaining-i)
                current.pop()
        
        backtrack(1,n)
        return result
