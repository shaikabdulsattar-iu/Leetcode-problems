class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        c = "".join(map(str, digits))
        d = int(c) + 1
        return list(map(int, str(d))) 
        