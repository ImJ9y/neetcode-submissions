class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for word in strs:
            nums = [0]  * 26
            for c in word:
                nums[ord(c) - ord('a')] += 1
            res[tuple(nums)].append(word)
        
        return list(res.values())



