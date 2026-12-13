class PrefixTree:
    class TrieNode:
        def __init__(self, char, isWord=False):
            self.char = char
            self.children = {}
            self.isWord = isWord

    def __init__(self, isWord=False):
        self.root = self.TrieNode('*')

    def insert(self, word: str) -> None:
        if self.search(word):
            return

        curr = self.root
        i = 0
        while i < len(word):
            if word[i] in curr.children:
                curr = curr.children[word[i]]
            else:
                child = self.TrieNode(word[i])
                curr.children[word[i]] = child
                curr = child
            i += 1
        
        curr.isWord = True
        
    def search(self, word: str) -> bool:
        curr = self.root
        for c in word:
            if c in curr.children:
                curr = curr.children[c]
            else:
                return False
        return curr.isWord
        

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for c in prefix:
            if c in curr.children:
                curr = curr.children[c]
            else:
                return False
        return True
        
        