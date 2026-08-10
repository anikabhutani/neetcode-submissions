class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for char in tokens:
            if char not in "*/+-":
                stack.append(int(char))
            else:
                curr1 = stack.pop()
                curr2 = stack.pop()
                if char == "+":
                    stack.append(curr1 + curr2)
                if char == "-":
                    stack.append(curr2 - curr1)
                if char == "*":
                    stack.append(curr1 * curr2)
                if char == "/":
                    stack.append(int(curr2 / curr1))
        
        return stack[0]