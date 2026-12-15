class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # use stack to store, when c then pop last, + then add last 3 and append, D then double and add , return sum
        stack=[]
        for op in operations:
            if op == '+':
                stack.append(stack[-1]+stack[-2])
            elif op == 'C':
                stack.pop()
            elif op == 'D':
                stack.append(2*stack[-1])
            else:
                stack.append(int(op))
        return sum(stack)
        