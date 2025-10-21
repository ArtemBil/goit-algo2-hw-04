class TrieNode:
    def __init__(self):
        self.children = {}
        self.value = None

class Trie:
    def __init__(self):
        self.root = TrieNode()
        self.size = 0

    def put(self, key, value=None):
        if not isinstance(key, str) or not key:
            raise TypeError(f"Illegal argument for put: key = {key} must be a non-empty string")
        current = self.root
        for char in key:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
        if current.value is None:
            self.size += 1
        current.value = value


class Homework(Trie):
    """
      - count_words_with_suffix(pattern) -> int
      - has_prefix(prefix) -> bool
    Case-sensitive. Handles bad inputs gracefully.
    """
    def __init__(self):
        super().__init__()

    def count_words_with_suffix(self, pattern) -> int:
        if not isinstance(pattern, str):
            return 0

        def dfs(node, prefix):
            count = 0
            if node.value is not None and prefix.endswith(pattern):
                count += 1
            for ch, child in node.children.items():
                count += dfs(child, prefix + ch)
            return count

        return dfs(self.root, "")

    def has_prefix(self, prefix) -> bool:
        if not isinstance(prefix, str):
            return False
        current = self.root
        for ch in prefix:
            if ch not in current.children:
                return False
            current = current.children[ch]
        return True

trie = Homework()
words = ["apple", "application", "banana", "cat"]
for i, word in enumerate(words):
    trie.put(word, i)

# Suffix checks
assert trie.count_words_with_suffix("e") == 1   # apple
assert trie.count_words_with_suffix("ion") == 1 # application
assert trie.count_words_with_suffix("a") == 1   # banana
assert trie.count_words_with_suffix("at") == 1  # cat

# Prefix checks
assert trie.has_prefix("app") is True   # apple, application
assert trie.has_prefix("bat") is False
assert trie.has_prefix("ban") is True   # banana
assert trie.has_prefix("ca") is True    # cat

print("All tests passed.")