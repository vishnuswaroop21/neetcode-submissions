from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t) or t == '': 
            return ''
        
        win = {}
        counts = Counter(t)
        l = 0
        reslen = float('infinity')
        resstart = 0
        need, have = 0, len(counts)
        
        for r, char in enumerate(s):
            if char in counts:
                win[char] = win.get(char, 0) + 1
                if win[char] == counts[char]:
                    need += 1 
            
            while need == have and l <= r:
                curr = r - l + 1
                if curr < reslen:
                    reslen = curr
                    resstart = l
                
                if s[l] in counts:
                    win[s[l]] -= 1
                    if win[s[l]] < counts[s[l]]:  # FIXED: changed != to <
                        need -= 1
                
                l += 1
        
        return s[resstart:resstart + reslen] if reslen != float('infinity') else ''