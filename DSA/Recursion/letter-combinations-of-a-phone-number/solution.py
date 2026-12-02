class Solution:
    def letterCombinations(self, digits):
        #your code goes here
        phone = {
            '2': 'abc', '3': 'def',
            '4': 'ghi', '5': 'jkl',
            '6': 'mno', '7': 'pqrs',
            '8': 'tuv', '9': 'wxyz'
        }
        result = []

        def backtrac(index,current_char):

            if index == len(digits):
                result.append(current_char)
                return
            
            letters = phone[digits[index]]

            for char in letters:

                backtrac(index+1,current_char + char)
        
        backtrac(0,"")
        return result