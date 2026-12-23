class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []

        n = len(path)
        i = 0
        while i < n:
            if path[i] == '/':
                i += 1
                continue

            val = ''
            while i < n and path[i] != '/':
                val += path[i]
                i += 1

            if val == '.':
                pass
            elif val == '..':
                if stack: stack.pop()
            else:
                stack.append(val)

        return '/' + '/'.join(stack)
                
            
            