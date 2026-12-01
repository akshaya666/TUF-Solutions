class Solution:


    def generateParenthesis(self, n):


        result = []

        def func(s,o,c):

            if len(s) == 2*n:
                result.append(s)
                return
            
            if o < n:

                func(s+'(',o+1,c)
            if c < o:

                func(s+')',o,c+1)
        
        func('',0,0)

        return result




        #your code goes here