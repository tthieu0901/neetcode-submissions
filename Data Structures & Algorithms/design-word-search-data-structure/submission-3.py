class TrieNode:
    def __init__(self, children = None, isEndOfWorld = False):
        self.children = children if children != None else {}
        self.isEndOfWorld = isEndOfWorld

class WordDictionary:

    def __init__(self):
        self.head = TrieNode()

    def addWord(self, word: str) -> None:
        p = self.head
        for ch in word:
            if ch not in p.children:
                p.children[ch] = TrieNode()
            p = p.children[ch]

        p.isEndOfWorld = True


    def search(self, word: str) -> bool:
        def search(p, idx):
            for i in range(idx, len(word)):
                ch = word[i]
                if ch != '.':
                    if ch not in p.children:
                        return False
                    p = p.children[ch]
                else:
                    for child in p.children.values():
                        if search(child, i + 1):
                            return True

                    return False

            return p.isEndOfWorld
        return search(self.head, 0)


                
        
