class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []

        n = len(path)
        i = 0
        while i < n:
            while i < n and path[i] == '/':
                i += 1

            if i == n:
                break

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
                
            
            