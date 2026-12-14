class Solution:
    def maxNumOfSubstrings(self, s: str) -> list[str]:
        # Find the first and last occurrence of each character
        first = {}
        last = {}
        for i, c in enumerate(s):
            if c not in first:
                first[c] = i
            last[c] = i

        # Find all valid substrings
        def get_substring(c):
            l = first[c]
            r = last[c]
            for i in range(l, r + 1):
                if last[s[i]] > r:
                    r = last[s[i]]
            return s[l:r+1]

        # Get all valid substrings and their lengths
        substrings = []
        for c in first:
            substring = get_substring(c)
            if substring:
                substrings.append(substring)

        # Sort by length and remove overlapping ones
        substrings.sort(key=len)
        result = []
        for substring in substrings:
            if not result or first[substring[0]] > last[result[-1][-1]]:
                result.append(substring)
        return result