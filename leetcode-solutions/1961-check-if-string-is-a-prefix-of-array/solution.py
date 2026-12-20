class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        cur = ""
        for word in words:
            cur += word
            if cur == s:
                return True
            if not s.startswith(cur):
                return False
        return False
