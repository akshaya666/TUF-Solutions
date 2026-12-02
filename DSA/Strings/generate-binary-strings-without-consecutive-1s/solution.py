class Solution:
    def generateBinaryStrings(self, n):
        # Your code goes here

        result = []
        def backtrack(s):

            if len(s) == n:
                result.append(s)
                return
            
            backtrack(s+'0')

            if not s or s[-1] !='1':
                backtrack(s+'1')
        
        backtrack('')

        return result
            


