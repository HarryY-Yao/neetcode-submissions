class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_map = {}
        s_map = {}

        for c in t:
            t_map[c] = t_map.get(c, 0) + 1
            s_map[c] = 0
    
        l, have = 0, 0
        need = len(t)
        res = ""
        min_length = float('inf')
        
        for r in range(len(s)):
            if s[r] in t_map:
                s_map[s[r]] += 1
                if s_map[s[r]] <= t_map[s[r]]:
                    have += 1
            
            while have == need:
                curr = s[l : r + 1]
                if (len(curr) < min_length):
                    res = s[l : r + 1]
                    min_length = len(curr)
                
                if s[l] in t_map:
                    s_map[s[l]] -= 1
                    if s_map[s[l]] < t_map[s[l]]:
                        have -= 1
                
                l += 1
                

        return res

        

            
            

