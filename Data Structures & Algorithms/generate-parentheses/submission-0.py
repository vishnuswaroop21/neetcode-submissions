class Solution:

    def generateParenthesis(self, n: int) -> List[str]:
        dp = [[] for _ in range(n + 1)]
        dp[0] = [""]  # Base case

        # Fill DP table for i from 1 to n
        for i in range(1, n + 1):
            for j in range(i):
                # Combine all valid combinations of j and i - j - 1
                for left in dp[j]:
                    for right in dp[i - j - 1]:
                        dp[i].append(f"({left}){right}")
        
        return dp[n]