class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n=len(s)
        i=0
        for word in words:
            for ch in word:
                if i<n and s[i]==ch:
                    i+=1
                else:

                    return False
            if i==n:
                return True
        return False
        