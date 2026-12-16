class Solution:
    def replaceDigits(self, s: str) -> str:
        l = list(s)
        length = len(l)
        for i in range(0,length,2):
            if i+1 < length:
                l[i+1] = chr(ord(l[i]) + int(l[i+1]))
        return "".join(l)        
