class WordDictionary:
    class Node:
        def __init__(self):
            self.children = {}
            self.end = False

    def __init__(self):
        self.root = self.Node()

    def addWord(self, word: str) -> None:
        curr = self.root
        i = 0
        while i < len(word):
            if word[i] in curr.children:
                curr = curr.children[word[i]]
            else:
                child = self.Node()
                curr.children[word[i]] = child
                curr = child
            i += 1
        curr.end = True

    def search(self, word: str) -> bool:
        return self.match(word, self.root)

    def match(self, word, curr):
        i = 0
        while i < len(word):
            if word[i] == '.':
                exists = False
                for child in curr.children:
                    exists = exists or self.match(word[i + 1:], curr.children[child])
                return exists
            if word[i] in curr.children:
                curr = curr.children[word[i]]
                i += 1
            else:
                return False
        return curr.end

