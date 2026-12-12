class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # 1. Check if s is already a subsequence of t (0 replacements).
        j = 0
        for ch in t:
            if j < n and s[j] == ch:
                j += 1
        if j == n:
            return True

        # 2. pref[i]: earliest index in t where s[0..i-1] finishes matching.
        pref = [-1] * n
        pos = 0
        for i in range(1, n):
            while pos < m and t[pos] != s[i - 1]:
                pos += 1
            if pos == m:
                break
            pref[i] = pos
            pos += 1

        # 3. suff[i]: latest index in t where s[i+1..n-1] starts matching.
        suff = [-1] * n
        suff[n - 1] = m
        rpos = m - 1
        for i in range(n - 2, -1, -1):
            while rpos >= 0 and t[rpos] != s[i + 1]:
                rpos -= 1
            if rpos < 0:
                break
            suff[i] = rpos
            rpos -= 1

        # 4. Try replacing s[i] with any char matching some t[k] in (pref[i], suff[i]).
        for i in range(n):
            left_ok = (i == 0) or (pref[i] != -1)
            right_ok = (i == n - 1) or (suff[i] != -1)
            if left_ok and right_ok and (pref[i] + 1 < suff[i]):
                return True

        return False
