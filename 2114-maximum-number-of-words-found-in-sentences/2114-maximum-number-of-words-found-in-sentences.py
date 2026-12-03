class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        ans = -float('inf')
        for sentence in sentences:
            l = len(sentence.split(" "))
            ans = max(l,ans)
        
        return ans