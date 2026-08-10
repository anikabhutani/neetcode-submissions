class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        charmap = {')':'(', ']':'[','}':'{'}
        for char in s:
            if char in charmap:
                if not stack or stack[-1] != charmap[char]:
                    return False
                stack.pop()
            else:
                stack.append(char)

        return len(stack) == 0