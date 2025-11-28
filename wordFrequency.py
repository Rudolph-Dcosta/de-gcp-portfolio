import sys
from collections import defaultdict

def wordFreq(fileName):
    freq = defaultdict(int)
    with open(fileName, 'r', encoding='utf-8') as f:
        for line in f:
            for word in line.strip().split():
                w = ''.join(ch for ch in word.lower() if ch.isalnum())
                if w:
                    freq[w] += 1

    return freq

if __name__ == "__main__":
 print(wordFreq("sample.txt"))