class Solution:
    def minWindow(self, s: str, t: str) -> str:
        #your code goes here

        from collections import Counter

        need = Counter(t)

        count = {}

        best_start = 0
        best_length = len(s)+1

        formed  = 0
        required = len(t)
        left = 0

        for right in range(len(s)):

            count[s[right]] = count.get(s[right],0) + 1

            if s[right] in need and count[s[right]] <=  need[s[right]]:

                formed +=1
            
            while formed == required:

                current_length = right - left +1

                if current_length < best_length:

                    best_length = current_length
                    best_start = left
                
                left_char = s[left]

                count[left_char] -=1

                if left_char in need and count[left_char] < need[left_char]:
                    formed-=1
                
                left+=1
        if best_length == len(s) +1:
            return ""
        return s[best_start:best_start+best_length]

