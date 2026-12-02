class Solution:
    def longestNonRepeatingSubstring(self, s):
        #your code goes here

        sub_string = ""

        maxl = 0
        left = 0
        for right in range(len(s)):

            if sub_string == "":
                sub_string += s[right]

            elif s[right] not in sub_string:
                sub_string += s[right]
            
            else:

                while s[right] in sub_string:
                    sub_string = sub_string[1:]
                
                sub_string += s[right]

            maxl = max(maxl,len(sub_string))
        return maxl
    
                    
            

