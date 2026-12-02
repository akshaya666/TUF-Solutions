class Solution:
    def exist(self, board, word):
        #your code goes here


        r = len(board)
        c = len(board[0])

        def dfs(row,col,index):

            if index == len(word):
                return True
            
            if row<0 or row >=r or col<0 or col>=c or board[row][col] != word[index]:
                return False
            
            orginal = board[row][col]
            board[row][col] = "#"

            found = dfs(row+1,col,index+1) or dfs(row-1,col,index+1) or dfs(row,col+1,index+1) or dfs(row,col-1,index+1)

            board[row][col] = orginal

            return found

        
        for i in range(r):

            for j in range(c):

                if dfs(i,j,0):
                    return True
        return False
