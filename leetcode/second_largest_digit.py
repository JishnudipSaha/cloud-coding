class Solution:
    def secondHighest(self, s: str) -> int:
        chrs = list(s)
        nums = list(set([int(ch) for ch in chrs if ch.isdigit()]))
        nums.sort()
        return -1 if len(nums) == 1 or len(nums) == 0 else nums[-2]