class Solution:
    def reverseDegree(self, s: str) -> int:
        result = 0
        s = 'a' + s
        for i, ch in enumerate(s):
            result += (123-ord(ch)) * i
        return result
