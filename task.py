import timeit

class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(self.size)]

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        key_hash = self.hash_function(key)
        key_value = [key, value]
        if self.table[key_hash] is None:
            self.table[key_hash] = list([key_value])
            return True
        else:
            for pair in self.table[key_hash]:
                if pair[0] == key:
                    pair[1] = value
                    return True
            self.table[key_hash].append(key_value)
            return True

    def get(self, key):
        key_hash = self.hash_function(key)
        if self.table[key_hash] is not None:
            for pair in self.table[key_hash]:
                if pair[0] == key:
                    return pair[1]
        return None

    def delete(self, key):
        key_hash = self.hash_function(key)
        bucket = self.table[key_hash]

        if bucket is not None:
            for i, pair in enumerate(bucket):
                if pair[0] == key:
                    bucket.pop(i)
                    return True

        return False


def kmp_prefix(pattern: str):
    lps = [0] * len(pattern)
    j = 0

    for i in range(1, len(pattern)):
        while j > 0 and pattern[i] != pattern[j]:
            j = lps[j - 1]

        if pattern[i] == pattern[j]:
            j += 1
            lps[i] = j

    return lps


def kmp_search(text: str, pattern: str) -> int:
    if not pattern:
        return 0

    lps = kmp_prefix(pattern)
    i = j = 0

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == len(pattern):
                return i - j 
        else:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return -1 


def boyer_moore_search(text: str, pattern: str) -> int:
    m = len(pattern)
    n = len(text)

    if m == 0:
        return 0
    if m > n:
        return -1

    last = {}
    for i, ch in enumerate(pattern):
        last[ch] = i

    i = 0 

    while i <= n - m:
        j = m - 1

        while j >= 0 and pattern[j] == text[i + j]:
            j -= 1

        if j < 0:
            return i

        bad_char = text[i + j]
        shift = j - last.get(bad_char, -1)
        i += max(1, shift)

    return -1

def rabin_karp_search(text: str, pattern: str) -> int:
    n = len(text)
    m = len(pattern)

    if m == 0:
        return 0
    if m > n:
        return -1

    base = 256
    mod = 10**9 + 7

    h = pow(base, m - 1, mod)

    hash_p = 0
    hash_t = 0

    for i in range(m):
        hash_p = (hash_p * base + ord(pattern[i])) % mod
        hash_t = (hash_t * base + ord(text[i])) % mod

    for i in range(n - m + 1):
        if hash_p == hash_t:
            if text[i:i + m] == pattern:
                return i

        if i < n - m:
            hash_t = (hash_t - ord(text[i]) * h) % mod
            hash_t = (hash_t * base + ord(text[i + m])) % mod
            hash_t = (hash_t + mod) % mod 

    return -1




def measure(algorithm, text: str, pattern: str, number: int = 10) -> float:
    t = timeit.timeit(lambda: algorithm(text, pattern), number=number)
    return t / number



def main():
    with open("article1.txt", encoding="cp1251") as f:
        text1 = f.read()

    with open("article2.txt", encoding="utf-8") as f:
        text2 = f.read()

    existing_sub1 = text1[100:130]
    fake_sub1 = "qwertyuiop123456789"

    existing_sub2 = text2[200:240]
    fake_sub2 = "zzzz_not_in_this_text"

    algorithms = [
        ("KMP", kmp_search),
        ("Boyer-Moore", boyer_moore_search),
        ("Rabin-Karp", rabin_karp_search),
    ]

    tests = [
        ("article1", text1, "existing", existing_sub1),
        ("article1", text1, "fake", fake_sub1),
        ("article2", text2, "existing", existing_sub2),
        ("article2", text2, "fake", fake_sub2),
    ]

    for text_name, text, kind, pattern in tests:
        print(f"\n=== {text_name}, substring: {kind} ===")
        for alg_name, alg in algorithms:
            avg_time = measure(alg, text, pattern, number=10)
            print(f"{alg_name:12s}: {avg_time:.8f} s")

if __name__ == "__main__":
    main()