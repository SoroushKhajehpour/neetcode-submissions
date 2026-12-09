class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = {"+", "-", "/", "*"}

        stack = []

        for token in tokens:
            if token in operators:
                if token == '+':
                    stack.append(stack.pop() + stack.pop())
                if token == '-':
                    num2 = stack.pop()
                    num1 = stack.pop()
                    stack.append(num1 - num2)
                if token == '*':
                    stack.append(stack.pop() * stack.pop())
                if token == '/':
                    num2 = stack.pop()
                    num1 = stack.pop()
                    stack.append(int(num1 / num2))
            else:
                stack.append(int(token))

        return stack[0]
    



