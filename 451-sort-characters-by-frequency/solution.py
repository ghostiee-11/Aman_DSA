from collections import Counter
class Solution:
    def frequencySort(self, s: str) -> str:
        count = Counter(s) # char -> cnt
        buckets = defaultdict(list) #freq -> [char]

        for char, cnt in count.items() :
            buckets[cnt].append(char)

        res = ""

        for i in range(len(s), 0, -1):
            for c in buckets[i]:
                res += c * i 

        return res





