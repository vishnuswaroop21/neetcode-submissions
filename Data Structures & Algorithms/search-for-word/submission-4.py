class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # Get dimensions of the board
        rows, cols = len(board), len(board[0])
        
        # Helper DFS function
        def dfs(r, c, index):
            # Base case: if we've matched all characters
            if index == len(word):
                return True
            
            # Check boundaries and if current cell matches the word character
            if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[index]:
                return False
            
            # Mark cell as visited by temporarily changing its value
            temp = board[r][c]
            board[r][c] = '#'
            
            # Explore all four directions
            found = (dfs(r + 1, c, index + 1) or
                    dfs(r - 1, c, index + 1) or
                    dfs(r, c + 1, index + 1) or
                    dfs(r, c - 1, index + 1))
            
            # Restore cell's original value (backtrack)
            board[r][c] = temp
            
            return found
        
        # Try starting from every cell in the board
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0]:
                    if dfs(r, c, 0):
                        return True
        
        return False