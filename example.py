class Solution(object):
    def mergeAlternately(self, word1, word2):
        count = len(word1) if len(word1) >= len(word2) else len(word2)
        result = ""
        for x in range(count):
            if(x < len(word1)):
                result += word1[x]
            if(x < len(word2)):
                result += word2[x]
        return result

s = Solution()

print(s.mergeAlternately("abcd", "pq"))