class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix=""
        for i in range(len(min(strs))):
            for j in range(1,len(strs)):
                if strs[0][i]!=strs[j][i]:
                    return prefix
            prefix+=strs[0][i]
        return prefix
        