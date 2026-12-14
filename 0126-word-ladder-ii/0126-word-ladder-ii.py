from collections import deque, defaultdict
import string

class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: list[str]) -> list[list[str]]:
        wordset = set(wordList)
        if endWord not in wordset:
            return []

        parents = defaultdict(set)      
        level = {beginWord}
        found = False

        while level and not found:
            wordset -= level            
            nxt = set()
            for w in level:
                for i in range(len(w)):
                    for c in string.ascii_lowercase:
                        if c == w[i]:
                            continue
                        nw = w[:i] + c + w[i+1:]
                        if nw in wordset:
                            nxt.add(nw)
                            parents[nw].add(w)
                            if nw == endWord:
                                found = True
            level = nxt

        if not found:
            return []

        res = []
        path = [endWord]

        def dfs(word):
            if word == beginWord:
                res.append(path[::-1])
                return
            for p in parents[word]:
                path.append(p)
                dfs(p)
                path.pop()

        dfs(endWord)
        return res