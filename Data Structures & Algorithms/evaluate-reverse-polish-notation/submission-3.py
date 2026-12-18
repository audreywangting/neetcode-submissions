class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # push numbers into stack and do the +-*/ when have one?
        cal = []

        for token in tokens:
            if token not in "+-*/":
                cal.append(int(token))
            else:
                b = cal.pop() # stack last in first out!!
                a = cal.pop()

                if token == "+":
                    val = a + b

                if token == "-":
                    val = a - b

                if token == "*":
                    val = a * b

                if token == "/":
                    val = int(a / b)

                cal.append(val)

        return cal[-1]

