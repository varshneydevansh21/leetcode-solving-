from collections import deque 
import string
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        wordset = set(wordList)
        if endWord not in wordset:
            return 0
        queue = deque()
        queue.append((beginWord, 1))
        while len(queue) != 0:
            curr_word, lvl = queue.popleft()
            if curr_word == endWord:
                return lvl
            #snippet 
            for i in range(0, len(curr_word)):
                for ch in string.ascii_lowercase: # "abcdefghijklmnopqrstuvwxyz"
                    if ch == curr_word[i]:
                        continue
                    new_word = curr_word[:i] + ch + curr_word[i+1:]
                    if new_word in wordset:
                        queue.append((new_word,lvl + 1))
                        wordset.remove(new_word)
        return 0