class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        l = most = 0
        freq: dict[int, int] = defaultdict(int) # type : cnt
        for r in range(len(fruits)):
            freq[fruits[r]] += 1
            while len(freq) > 2:
                freq[fruits[l]] -= 1
                if freq[fruits[l]] == 0:
                    del freq[fruits[l]]
                l += 1
            most = max(most, r - l + 1) # each tree gives one fruit
        return most


        