class Solution:
    def simplifyPath(self, path: str) -> str:
        s = []

        i = 0
        while i < len(path):
            while i < len(path) and path[i] == '/':
                i += 1
            
            if i == len(path):
                break
            
            val = ''
            while i < len(path) and path[i] != '/':
                val += path[i]
                i += 1

            if val == '..':
                if s: s.pop()
            elif val != '.':
                s.append(val)

        return '/' + '/'.join(s)
            
                
            
            