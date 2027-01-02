class Solution:
    def canIWin(self, maxChoosableInteger: int, desiredTotal: int) -> bool:
        if maxChoosableInteger*(maxChoosableInteger+1)/2 < desiredTotal:
            return False

        @cache
        def play(total, mask):
            for n in range(1, maxChoosableInteger+1):
                if (1 << n) & mask:
                    continue
                new_total = total+n
                if new_total >= desiredTotal:
                    return True
                if not play(new_total, mask | 1 << n):
                    return True
            return False
        
        return play(0, 0)