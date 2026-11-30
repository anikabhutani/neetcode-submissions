class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {"(":")", "{":"}", "[":"]"}

        stack = []

        for c in s:
            if c in mapping:
                stack.append(c)
            else:
                if len(stack) == 0:
                    return False
                curr = stack.pop()
                if mapping[curr] != c:
                    return False
        
        if len(stack) == 0:
            return True
        
        return False