
class Solution:
    def addDigits(self, num: int) -> int:
        def add(n: int) -> int:
            sum_ = 0
            while n > 0:
                sum_ += n % 10
                n = n // 10
            return sum_

        while num >= 10:
            num = add(num)
        return num