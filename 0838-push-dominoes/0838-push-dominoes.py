class Solution:
    def pushDominoes(self, dominoes: str) -> str:
        s = 'L' + dominoes + 'R'
        res = []
        i = 0
        
        for j in range(1, len(s)):
            if s[j] == '.':
                continue
            
            mid_len = j - i - 1
            if i > 0:
                res.append(s[i])
                
            if s[i] == s[j]:
                res.append(s[i] * mid_len)
            elif s[i] == 'L' and s[j] == 'R':
                res.append('.' * mid_len)
            else:
                half = mid_len // 2
                rem = mid_len % 2
                res.append('R' * half + '.' * rem + 'L' * half)
                
            i = j
            
        return "".join(res)