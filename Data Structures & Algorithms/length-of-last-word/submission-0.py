class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s = s.strip()
        target = -1
        for i in range(len(s) - 1, 0, -1):
            if s[i] == " ":
                target = i
                break
        
        return len(s) - target - 1