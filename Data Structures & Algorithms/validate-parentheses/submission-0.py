class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {")": "(", "]": "[", "}": "{"}
        for x in s:
            if x in "([{":
                stack.append(x)
            else:
                if not stack:
                    return False

                if stack[-1] == pairs[x]:
                    stack.pop()
                else:
                    return False

        return len(stack) == 0