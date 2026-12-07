from collections import defaultdict

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        if len(s) < 1:
            return True
        for i in s:
            # put it in expected match as a stack
            if i == "(":
                stack.append(")")
            elif i == "{":
                stack.append("}")
            elif i == "[":
                stack.append("]")
            else:
                # if there is no stack to pop its false
                if len(stack) < 1:
                    return False
                
                # if the new stack has the wrong expected end its wrong
                end = stack.pop()
                if i != end:
                    return False

        # the stack must be empty at the end or its false
        return len(stack) == 0