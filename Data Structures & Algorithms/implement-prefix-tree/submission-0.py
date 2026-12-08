class PrefixTree:
    
    def __init__(self):
        self.node = Node()

    def insert(self, word: str) -> None:
        cur = self.node
        for w in word:
            if w not in cur.characters:
                cur.characters[w] = Node()
            cur = cur.characters[w]
        cur.isEnd = True                

    def search(self, word: str) -> bool:
        cur = self.node

        for w in word:
            if w not in cur.characters:
                return False
            cur = cur.characters[w]

        return cur.isEnd

    def startsWith(self, prefix: str) -> bool:
        cur = self.node 

        for w in prefix:
            if w not in cur.characters:
                return False
            cur = cur.characters[w]
        
        return True

class Node:
    def __init__(self):
        self.characters = {}
        self.isEnd = False
