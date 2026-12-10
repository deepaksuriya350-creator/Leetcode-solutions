class Solution:
    def longestDupSubstring(self, s: str) -> str:
        l = len(s)
        base = 30
        hashes = [0] * (l+1)
        mod = (1 << 61) - 1

        for i, ch in enumerate(s):
            hashes[i+1] = (hashes[i] * base + ord(ch) - 97) % mod
        
        left, right = 0, l
        sbsrt = ''

        while left <= right:
            mid = (left + right) // 2

            seen = set()
            p = pow(base, mid, mod)
            found = None

            for i in range(0, l - mid + 1):
                hsh = (hashes[i + mid] - hashes[i] * p) % mod

                if hsh in seen:
                    found = s[i: i + mid]
                    break

                seen.add(hsh)
            
            if found is not None:
                sbsrt = found
                left = mid + 1
            else:
                right = mid - 1
        
        return sbsrt