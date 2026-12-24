class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""
        prefix=strs[0]
        for x in strs[1:]:
            while not x.startswith(prefix):
                prefix=prefix[:-1]
                if not prefix:
                    return ""
        return prefix