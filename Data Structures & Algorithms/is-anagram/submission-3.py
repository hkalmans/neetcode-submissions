class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        cous, cout = {}, {}

        for i in range(len(s)):
            cous[s[i]] = 1 + cous.get(s[i], 0)
            cout[t[i]] = 1 + cout.get(t[i], 0)

        return cous == cout