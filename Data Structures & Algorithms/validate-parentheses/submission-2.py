class Solution:
    def isValid(self, s: str) -> bool:
        def is_match(a, b):
            return (
                (a == '(' and b == ')')
                or (a == '[' and b == ']')
                or (a == '{' and b == '}')
            )

        stack = []

        for ch in s:
            if ch in ('(', '[', '{'):
                stack.append(ch)
            else:
                if len(stack) == 0:
                    return False

                last_ch = stack[-1]
                if is_match(last_ch, ch):
                    stack.pop()
                else:
                    return False

        return len(stack) == 0