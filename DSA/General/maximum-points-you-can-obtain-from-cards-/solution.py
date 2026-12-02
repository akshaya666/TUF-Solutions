class Solution:
    def maxScore(self, cardScore, k):
        #your code goes here

        n = len(cardScore)

        current = sum(cardScore[:k])

        answer = current

        right = n-1

        for left in range(k-1,-1,-1):

            current-= cardScore[left]
            current+= cardScore[right]
            answer = max(answer,current)
            right-=1
        
        return answer

