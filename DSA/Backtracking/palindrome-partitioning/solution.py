class Solution:
    def partition(self, s: str):

        result = []
        current = []

        def is_palindrome(strng):

            return strng == strng[::-1]

        def solve(index):

            if index == len(s):
                result.append(current.copy())
                return
            
            for i in range(index,len(s)):

                if is_palindrome(s[index:i+1]):

                    current.append(s[index:i+1])
                    solve(i+1)
                    current.pop()
        solve(0)
        return result




