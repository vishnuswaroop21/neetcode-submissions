from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(t) > len(s):
            return ""
        
        target_counts = Counter(t)
        required = len(target_counts)
        window_counts = {}
        formed = 0
        l, r = 0, 0
        min_len = float('inf')
        min_start = 0
        
        for r in range(len(s)):
            char = s[r]
            
            # Add current character to window
            if char in target_counts:
                window_counts[char] = window_counts.get(char, 0) + 1
                if window_counts[char] == target_counts[char]:
                    formed += 1
            
            # Try to shrink the window from left while it's valid
            while formed == required and l <= r:
                # Update result if this window is smaller
                current_len = r - l + 1
                if current_len < min_len:
                    min_len = current_len
                    min_start = l
                
                # Remove left character from window
                left_char = s[l]
                if left_char in target_counts:
                    window_counts[left_char] -= 1
                    if window_counts[left_char] < target_counts[left_char]:
                        formed -= 1
                l += 1
        
        return s[min_start:min_start + min_len] if min_len != float('inf') else ""